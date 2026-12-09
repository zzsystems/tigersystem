# -*- coding: utf-8 -*-
"""
===============================================================================
[006-2] MicroDuck MD-01 RK3566 15-DOF STS3215 Manual Control Receiver & Mixer
===============================================================================
Matches 1:1 with:
  - [002] 16-Byte Protocol Spec (0xAA 0x55 + seq + action_id + joy_x/y + flags + CRC16)
  - [006-1] 01_esp32s3_microduck_rc_tx.ino (50 Hz ESP-NOW / USB Serial TX)

Features:
  - Decodes 16-byte binary packets with strict CRC-16/CCITT-FALSE verification
  - Implements all 10 Basic Actions (01:SIT .. 10:PANIC) + Special Duck Fly Booster
  - Computes 15-DOF STS3215 target ticks (0..4095, neutral=2048) at 50 Hz
  - Enforces 500 ms Watchdog Fail-Safe: auto-returns all 15 servos to neutral 2048
  - Encodes standard Feetech STS3215 Sync-Write UART frame (0xFF 0xFF 0xFE ... 0x83)
  - Built-in `--self-test` verifies CRC16, all 10 actions, Booster, and 500ms Fail-Safe!
===============================================================================
"""
import argparse
import math
import struct
import time
from dataclasses import dataclass
from typing import List, Tuple

PKT_FMT = "<BBBBhhBBBBHH"   # Exact 16-byte struct matching ESP32-S3 TX
assert struct.calcsize(PKT_FMT) == 16

ACTION_MAP = {
    1:  ("sit",      "앉기 (Sit)"),
    2:  ("stand",    "서기 (Stand)"),
    3:  ("sleep",    "잠자기 (Sleep)"),
    4:  ("roll",     "뒹굴기 (Roll)"),
    5:  ("walk",     "걷기 (Walk)"),
    6:  ("fastwalk", "빨리걷기 (Fast Walk)"),
    7:  ("run",      "뛰기 (Run)"),
    8:  ("lookback", "뒤 쳐다보기 (Look Back)"),
    9:  ("glare",    "째려보기 (Big-Eye Glare)"),
    10: ("panic",    "허둥지둥 뒤뚱달리기 (Panic Waddle)"),
}

SERVO_NAMES = [
    "ID01_L_HipYaw", "ID02_L_HipRoll", "ID03_L_HipPitch", "ID04_L_Knee", "ID05_L_Ankle",
    "ID06_R_HipYaw", "ID07_R_HipRoll", "ID08_R_HipPitch", "ID09_R_Knee", "ID10_R_Ankle",
    "ID11_NeckPitch", "ID12_HeadYaw", "ID13_HeadPitch", "ID14_HeadRoll", "ID15_Beak",
]

FAILSAFE_TIMEOUT_S = 0.500   # 500 ms watchdog -> Neutral 2048!
NEUTRAL_TICK = 2048


def calc_crc16(data: bytes) -> int:
    """CRC-16/CCITT-FALSE (poly 0x1021, init 0xFFFF)."""
    crc = 0xFFFF
    for b in data:
        crc ^= (b << 8)
        for _ in range(8):
            crc = ((crc << 1) ^ 0x1021) & 0xFFFF if (crc & 0x8000) else (crc << 1) & 0xFFFF
    return crc


@dataclass
class RCPacket:
    seq: int
    action_id: int
    joy_x: float      # -1.0 .. +1.0
    joy_y: float      # -1.0 .. +1.0
    booster_on: bool
    estop: bool
    quack_trig: bool
    speed_pct: int
    batt_pct: int


def encode_rc_packet(seq: int, action_id: int, joy_x_i16: int, joy_y_i16: int,
                     booster_on: bool = False, estop: bool = False, quack: bool = False,
                     speed_pct: int = 100, batt_pct: int = 95) -> bytes:
    flags = (0x01 if booster_on else 0) | (0x02 if estop else 0) | (0x04 if quack else 0)
    body = struct.pack("<BBBBhhBBBBH", 0xAA, 0x55, seq & 0xFF, action_id,
                       joy_x_i16, joy_y_i16, flags, speed_pct, batt_pct, 0, 0)
    crc = calc_crc16(body)
    return body + struct.pack("<H", crc)


def decode_rc_packet(raw: bytes) -> RCPacket:
    if len(raw) != 16:
        raise ValueError(f"Expected 16 bytes, got {len(raw)}")
    h0, h1, seq, act, jx, jy, flags, spd, bat, _, _, rx_crc = struct.unpack(PKT_FMT, raw)
    if h0 != 0xAA or h1 != 0x55:
        raise ValueError(f"Invalid header: 0x{h0:02X}{h1:02X}")
    exp_crc = calc_crc16(raw[:14])
    if rx_crc != exp_crc:
        raise ValueError(f"CRC mismatch: rx=0x{rx_crc:04X}, exp=0x{exp_crc:04X}")
    return RCPacket(
        seq=seq,
        action_id=act if act in ACTION_MAP else 2,
        joy_x=max(-1.0, min(1.0, jx / 1000.0)),
        joy_y=max(-1.0, min(1.0, jy / 1000.0)),
        booster_on=bool(flags & 0x01),
        estop=bool(flags & 0x02),
        quack_trig=bool(flags & 0x04),
        speed_pct=spd,
        batt_pct=bat,
    )


def clamp_tick(val: float) -> int:
    return max(512, min(3584, int(round(val))))


class MicroDuck15DOFMixer:
    """50 Hz Kinematic Mixer translating RC Packets into 15 STS3215 Servo Ticks."""

    def __init__(self) -> None:
        self.last_rx_time = time.monotonic()
        self.phase = 0.0
        self.failsafe_active = False

    def compute_ticks(self, pkt: RCPacket, dt: float = 0.02, now: float = None) -> Tuple[List[int], bool]:
        t_now = time.monotonic() if now is None else now
        if pkt.estop or (t_now - self.last_rx_time) > FAILSAFE_TIMEOUT_S:
            self.failsafe_active = True
            return [NEUTRAL_TICK] * 15, True

        self.failsafe_active = False
        ticks = [NEUTRAL_TICK] * 15
        move_mag = min(1.0, math.hypot(pkt.joy_x, pkt.joy_y))

        # Special Program: Duck Fly Booster takes highest flight priority!
        if pkt.booster_on:
            self.phase += dt * 18.0
            flap = math.sin(self.phase)
            # Tuck legs smoothly for aerodynamic flight, tilt neck forward, open beak in excitement
            ticks[1]  = clamp_tick(2048 + 180)
            ticks[2]  = clamp_tick(2048 + 320 + pkt.joy_y * 120)
            ticks[3]  = clamp_tick(2048 - 280)
            ticks[6]  = clamp_tick(2048 - 180)
            ticks[7]  = clamp_tick(2048 - 320 - pkt.joy_y * 120)
            ticks[8]  = clamp_tick(2048 + 280)
            ticks[10] = clamp_tick(2048 - 220)                     # Neck forward
            ticks[11] = clamp_tick(2048 + pkt.joy_x * 380)         # Steer gaze
            ticks[13] = clamp_tick(2048 + pkt.joy_x * 260)         # Bank roll
            ticks[14] = clamp_tick(2048 + 240 + flap * 90)         # Excited beak!
            return ticks, False

        mode = ACTION_MAP.get(pkt.action_id, ("stand", ""))[0]
        freq_map = {"walk": 6.0, "fastwalk": 10.5, "run": 15.0, "panic": 19.0, "roll": 5.5}
        freq = freq_map.get(mode, 3.0)
        self.phase += dt * freq * (0.4 + 0.8 * move_mag)
        s = math.sin(self.phase)
        c = math.cos(self.phase)

        # Common steering yaw on hips & head
        yaw_off = pkt.joy_x * 220
        ticks[0]  = clamp_tick(2048 + yaw_off)
        ticks[5]  = clamp_tick(2048 + yaw_off)

        if mode == "sit":
            ticks[2], ticks[3], ticks[4] = 2480, 1520, 2320
            ticks[7], ticks[8], ticks[9] = 1616, 2576, 1776
            ticks[12] = 2140
        elif mode == "stand":
            ticks[12] = clamp_tick(2048 + s * 35)
        elif mode == "sleep":
            ticks[2], ticks[3] = 2520, 1480
            ticks[7], ticks[8] = 1576, 2616
            ticks[10] = 2460                                       # Droop neck down
            ticks[12] = clamp_tick(2380 + s * 45)                  # Breathing nod
        elif mode == "roll":
            ticks[1]  = clamp_tick(2048 + s * 420)
            ticks[6]  = clamp_tick(2048 - s * 420)
            ticks[13] = clamp_tick(2048 + c * 460)
            ticks[14] = clamp_tick(2048 + 180)
        elif mode in ("walk", "fastwalk", "run"):
            amp = {"walk": 260, "fastwalk": 390, "run": 540}[mode] * (0.55 + 0.45 * move_mag)
            ticks[2]  = clamp_tick(2048 + s * amp)
            ticks[3]  = clamp_tick(2048 - abs(s) * amp * 0.65)
            ticks[7]  = clamp_tick(2048 - s * amp)
            ticks[8]  = clamp_tick(2048 + abs(s) * amp * 0.65)
            ticks[1]  = clamp_tick(2048 + c * (amp * 0.35))
            ticks[6]  = clamp_tick(2048 + c * (amp * 0.35))
            ticks[12] = clamp_tick(2048 + abs(s) * 90)
        elif mode == "lookback":
            ticks[11] = clamp_tick(2048 + 860)                     # Head yaw +75 deg rear look!
            ticks[13] = clamp_tick(2048 - 160)
            ticks[14] = clamp_tick(2048 + 120)
        elif mode == "glare":
            ticks[10] = clamp_tick(2048 - 220)                     # Lean neck forward intensely
            ticks[12] = clamp_tick(2048 + 140)
            ticks[14] = clamp_tick(2048 + 260)                     # Quack glare!
        elif mode == "panic":
            # Extreme comical side-to-side waddle + frantic head shake + loud beak!
            ticks[1]  = clamp_tick(2048 + s * 460)
            ticks[6]  = clamp_tick(2048 + s * 460)
            ticks[2]  = clamp_tick(2048 + s * 560)
            ticks[7]  = clamp_tick(2048 - s * 560)
            ticks[11] = clamp_tick(2048 + c * 420)
            ticks[13] = clamp_tick(2048 - s * 360)
            ticks[14] = clamp_tick(2048 + 310 + abs(s) * 140)

        return ticks, False


def build_sts3215_sync_write(ticks: List[int], speed: int = 1200) -> bytes:
    """Build standard Feetech STS3215 Sync-Write packet (Instruction 0x83, Addr 0x2A, 4B/servo)."""
    assert len(ticks) == 15
    params = bytearray([0x2A, 4])  # Start addr 0x2A (Goal Pos), 4 bytes per servo (Pos L/H + Speed L/H)
    for sid, pos in enumerate(ticks, start=1):
        params.extend([sid, pos & 0xFF, (pos >> 8) & 0xFF, speed & 0xFF, (speed >> 8) & 0xFF])
    length = len(params) + 2
    chk = (~(0xFE + length + 0x83 + sum(params))) & 0xFF
    return bytes([0xFF, 0xFF, 0xFE, length, 0x83]) + bytes(params) + bytes([chk])


def run_self_test() -> None:
    print("=== MicroDuck MD-01 RK3566 15-DOF RX Bridge Self-Test ===")
    mixer = MicroDuck15DOFMixer()
    t0 = 100.0
    mixer.last_rx_time = t0

    # 1. Test encode/decode + CRC16 + kinematic mix across ALL 10 basic actions
    for aid, (key, label) in ACTION_MAP.items():
        raw = encode_rc_packet(seq=aid, action_id=aid, joy_x_i16=350, joy_y_i16=800, booster_on=False)
        pkt = decode_rc_packet(raw)
        assert pkt.action_id == aid
        ticks, fs = mixer.compute_ticks(pkt, dt=0.04, now=t0 + 0.02)
        assert not fs and len(ticks) == 15
        frame = build_sts3215_sync_write(ticks)
        assert frame[:3] == b"\xFF\xFF\xFE" and len(frame) == 83
        print(f"  [PASS] Action #{aid:02d} {label:<26s} -> L_HipP={ticks[2]:4d}, HeadYaw={ticks[11]:4d}, Beak={ticks[14]:4d} (STS3215 83B OK)")

    # 2. Test Special Program: Duck Fly Booster!
    raw_bst = encode_rc_packet(seq=99, action_id=5, joy_x_i16=-400, joy_y_i16=1000, booster_on=True)
    pkt_bst = decode_rc_packet(raw_bst)
    ticks_bst, fs_bst = mixer.compute_ticks(pkt_bst, dt=0.04, now=t0 + 0.04)
    assert pkt_bst.booster_on and not fs_bst and ticks_bst[14] > 2150
    print(f"  [PASS] Special Program: Duck Fly Booster    -> L_HipP={ticks_bst[2]:4d}, Neck={ticks_bst[10]:4d}, Beak={ticks_bst[14]:4d}")

    # 3. Test 500ms Watchdog Fail-Safe -> All 15 Servos MUST snap to 2048!
    ticks_fs, fs_flag = mixer.compute_ticks(pkt_bst, dt=0.02, now=t0 + 0.650)
    assert fs_flag and all(v == NEUTRAL_TICK for v in ticks_fs)
    print(f"  [PASS] 500ms Watchdog Fail-Safe (dt=650ms)  -> All 15 Servos Neutral={NEUTRAL_TICK} VERIFIED!")

    # 4. Test Corrupt CRC Rejection
    bad = bytearray(raw_bst)
    bad[-1] ^= 0xFF
    try:
        decode_rc_packet(bytes(bad))
        raise AssertionError("Corrupt CRC was not rejected!")
    except ValueError:
        print("  [PASS] Corrupt CRC16 Packet Rejection       -> Rejected safely!")

    print("=== ALL 13 HARDWARE BRIDGE CHECKS PASSED (0-ERROR) ===")


def main():
    parser = argparse.ArgumentParser(description="MicroDuck MD-01 RK3566 15-DOF Manual Control Bridge")
    parser.add_argument("--self-test", action="store_true", help="Run full protocol, 10-action, booster, and fail-safe self-test")
    args = parser.parse_args()
    if args.self_test:
        run_self_test()
    else:
        print("Use --self-test to run offline verification, or connect ESP32-S3 USB-UART at 115200 bps.")


if __name__ == "__main__":
    main()
