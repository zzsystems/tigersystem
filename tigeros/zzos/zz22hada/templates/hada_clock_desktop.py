r"""
Hada AI 시계 — OpenAI Hada Studio Illustrator Clock (Windows 데스크톱 버전)
- 외부 패키지 설치 0개 (Python 표준 라이브러리 tkinter / math / datetime / re 전용)
- 실행: python "result\[003]_sam_altman_clock_desktop.py"
"""

import datetime
import math
import re
import tkinter as tk


CX, CY, R = 280, 280, 196
R_NUM = 152
L_MIN = 122
L_HOUR = 86
L_SEC = 138


class Hada StudioClockApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Hada AI 시계 — OpenAI Hada Studio Illustrator Clock (Desktop)")
        self.root.configure(bg="#2b2b2b")
        self.root.resizable(False, False)

        self.speed = 2.0
        self.mode = "replay"  # replay | live | manual
        self.show_second = False
        self.job_id = None
        self.step_token = 0

        self.cur_min = [CX, CY]
        self.cur_hour = [CX, CY]

        self._build_ui()
        self.start_replay()

    def _build_ui(self) -> None:
        # Top control bar
        top = tk.Frame(self.root, bg="#222222", pady=8, padx=10)
        top.pack(fill="x")

        tk.Label(
            top,
            text="Ai  Hada AI 시계 (Hada Studio 1:1)",
            fg="#f3f4f6",
            bg="#222222",
            font=("Segoe UI", 11, "bold"),
        ).pack(side="left")

        btn_style = {
            "bg": "#383838",
            "fg": "#ffffff",
            "activebackground": "#4b5563",
            "activeforeground": "#ffffff",
            "relief": "flat",
            "padx": 9,
            "pady": 4,
            "font": ("Segoe UI", 9, "bold"),
            "cursor": "hand2",
        }

        tk.Button(top, text="▶ 시연 재생", command=self.start_replay, bg="#0284c7", fg="#fff", relief="flat", padx=9, pady=4, font=("Segoe UI", 9, "bold"), cursor="hand2").pack(side="right", padx=3)
        tk.Button(top, text="🕒 실시간", command=self.start_live, **btn_style).pack(side="right", padx=3)
        tk.Button(top, text="🔴 초침", command=self.toggle_second, **btn_style).pack(side="right", padx=3)

        # Dark Illustrator canvas frame
        stage = tk.Frame(self.root, bg="#4a4a4a", padx=22, pady=18)
        stage.pack()

        self.canvas = tk.Canvas(
            stage,
            width=560,
            height=560,
            bg="#f3f3f3",
            highlightthickness=1,
            highlightbackground="#222222",
        )
        self.canvas.pack()

        # Subtitle banner
        self.subtitle_var = tk.StringVar(value="Hada Studio 준비 중...")
        tk.Label(
            self.root,
            textvariable=self.subtitle_var,
            bg="#18181b",
            fg="#fde047",
            font=("Malgun Gothic", 10, "bold"),
            pady=7,
        ).pack(fill="x")

        # Natural language command bar
        cmd_frame = tk.Frame(self.root, bg="#242424", padx=10, pady=8)
        cmd_frame.pack(fill="x")

        self.cmd_entry = tk.Entry(
            cmd_frame,
            bg="#141414",
            fg="#f4f4f5",
            insertbackground="#38bdf8",
            relief="flat",
            font=("Malgun Gothic", 10),
        )
        self.cmd_entry.pack(side="left", fill="x", expand=True, ipady=6, padx=(0, 8))
        self.cmd_entry.insert(0, "지금 시간으로 맞춰줘")
        self.cmd_entry.bind("<Return>", lambda _e: self.on_command())

        tk.Button(
            cmd_frame,
            text="실행 ↵",
            command=self.on_command,
            bg="#2563eb",
            fg="#ffffff",
            relief="flat",
            padx=14,
            pady=5,
            font=("Malgun Gothic", 9, "bold"),
            cursor="hand2",
        ).pack(side="right")

        # SVG-like Canvas items
        self.bezel_id = None
        self.num_ids = []
        self.min_id = None
        self.hour_id = None
        self.sec_id = None
        self.hub_id = None
        self.guide_ids = []
        self.cursor_id = None
        self.lorem_ids = []

    def _cancel(self) -> int:
        if self.job_id is not None:
            self.root.after_cancel(self.job_id)
            self.job_id = None
        self.step_token += 1
        return self.step_token

    def _hand_coords(self, h: int, m: int, s: float = 0.0):
        min_rad = math.radians((m + s / 60.0) * 6.0 - 90.0)
        hour_rad = math.radians(((h % 12) + m / 60.0 + s / 3600.0) * 30.0 - 90.0)
        sec_rad = math.radians(s * 6.0 - 90.0)
        return (
            (CX + L_MIN * math.cos(min_rad), CY + L_MIN * math.sin(min_rad)),
            (CX + L_HOUR * math.cos(hour_rad), CY + L_HOUR * math.sin(hour_rad)),
            (CX + L_SEC * math.cos(sec_rad), CY + L_SEC * math.sin(sec_rad)),
        )

    def _draw_cursor(self, x: float, y: float) -> None:
        if self.cursor_id:
            self.canvas.delete(self.cursor_id)
        pts = [x, y, x, y + 20, x + 5.5, y + 15.5, x + 9.5, y + 22.5, x + 12.5, y + 20.8, x + 8.5, y + 14, x + 15, y + 13.5]
        self.cursor_id = self.canvas.create_polygon(pts, fill="#0a0a0a", outline="#ffffff", width=1.5)

    def _clear_guides(self) -> None:
        for gid in self.guide_ids:
            self.canvas.delete(gid)
        self.guide_ids.clear()

    def _draw_guides(self, x: float, y: float, label: str = "anchor") -> None:
        self._clear_guides()
        self.guide_ids.append(self.canvas.create_line(x, y, CX, y, fill="#e040fb", width=1))
        self.guide_ids.append(self.canvas.create_text(x + 24, y - 9, text=label, fill="#e040fb", font=("Segoe UI", 8)))
        self.guide_ids.append(self.canvas.create_line(x, y, x, 435, fill="#7cb342", width=1))
        self.guide_ids.append(self.canvas.create_text(x, 444, text="glyphbound", fill="#7cb342", font=("Segoe UI", 8)))
        box = self.canvas.create_rectangle(x + 14, y - 18, x + 96, y + 12, fill="#bcbcbc", outline="#8a8a8a")
        txt = self.canvas.create_text(x + 55, y - 3, text=f"X: {x:.1f} pt\nY: {y:.1f} pt", fill="#111111", font=("Consolas", 8))
        self.guide_ids.extend([box, txt])

    def _reset_artboard(self) -> None:
        self.canvas.delete("all")
        self.bezel_id = None
        self.num_ids.clear()
        self.min_id = None
        self.hour_id = None
        self.sec_id = None
        self.hub_id = None
        self.guide_ids.clear()
        self.cursor_id = None

    def start_replay(self) -> None:
        token = self._cancel()
        self.mode = "replay"
        self._reset_artboard()
        self.subtitle_var.set("1단계: Ellipse Tool — 시계 외곽 베젤 작도 중")
        self._animate_bezel(0, token)

    def _animate_bezel(self, step: int, token: int) -> None:
        if token != self.step_token:
            return
        total = 24
        extent = -359.9 * (step / total)
        if self.bezel_id:
            self.canvas.delete(self.bezel_id)
        if step < total:
            self.bezel_id = self.canvas.create_arc(
                CX - R, CY - R, CX + R, CY + R,
                start=90, extent=extent, style="arc", outline="#0a0a0a", width=3.5
            )
            ang = math.radians(-90 + 360 * (step / total))
            self._draw_cursor(CX + R * math.cos(ang), CY + R * math.sin(ang))
            self.job_id = self.root.after(int(24 / self.speed), lambda: self._animate_bezel(step + 1, token))
        else:
            self.bezel_id = self.canvas.create_oval(
                CX - R, CY - R, CX + R, CY + R, outline="#0a0a0a", width=3.5
            )
            self.subtitle_var.set('2단계: "네, 숫자를 생각했어요" — Myriad Pro 30pt 숫자 배치 중')
            self.job_id = self.root.after(180, lambda: self._place_number(0, False, token))

    def _place_number(self, idx: int, typed: bool, token: int) -> None:
        if token != self.step_token:
            return
        if idx >= 12:
            self.subtitle_var.set('3단계: "시침이랑 분침도 넣고" — 10:10 초기 바늘 작도 중')
            self.job_id = self.root.after(160, lambda: self._draw_initial_hands(token))
            return

        if idx == 2:
            self.subtitle_var.set('2단계: "숫자를 더 빨리 넣어 줘" — 1~11 초고속 배치 중')

        ang = math.radians(idx * 30 - 90)
        nx = CX + R_NUM * math.cos(ang)
        ny = CY + R_NUM * math.sin(ang)
        label = str(12 if idx == 0 else idx)
        self._draw_cursor(nx, ny)

        for lid in self.lorem_ids:
            self.canvas.delete(lid)
        self.lorem_ids.clear()

        if not typed:
            r_id = self.canvas.create_rectangle(nx - 34, ny - 11, nx + 34, ny + 11, fill="#1f1f1f", outline="")
            t_id = self.canvas.create_text(nx, ny, text="Lorem ipsum", fill="#ffffff", font=("Segoe UI", 9))
            self.lorem_ids.extend([r_id, t_id])
            delay = 220 if idx < 2 else 65
            self.job_id = self.root.after(int(delay / self.speed), lambda: self._place_number(idx, True, token))
        else:
            nid = self.canvas.create_text(nx, ny, text=label, fill="#111111", font=("Segoe UI", 21))
            self.num_ids.append(nid)
            delay = 160 if idx < 2 else 55
            self.job_id = self.root.after(int(delay / self.speed), lambda: self._place_number(idx + 1, False, token))

    def _draw_initial_hands(self, token: int) -> None:
        if token != self.step_token:
            return
        m_pt, h_pt, _ = self._hand_coords(10, 10, 0)
        self.cur_min = list(m_pt)
        self.cur_hour = list(h_pt)
        self.min_id = self.canvas.create_line(CX, CY, m_pt[0], m_pt[1], fill="#0a0a0a", width=4.4, capstyle="round")
        self.hour_id = self.canvas.create_line(CX, CY, h_pt[0], h_pt[1], fill="#0a0a0a", width=4.6, capstyle="round")
        self.hub_id = self.canvas.create_oval(CX - 7, CY - 7, CX + 7, CY + 7, fill="#f3f3f3", outline="#0a0a0a", width=3.5)
        self._draw_cursor(h_pt[0], h_pt[1])

        now = datetime.datetime.now()
        self.subtitle_var.set(f'4단계: "지금 시간으로 맞춰 줄래?" ({now:%H:%M}) — 앵커 드래그 중')
        self.job_id = self.root.after(320, lambda: self._animate_adjust(now.hour, now.minute, now.second, True, 0, token))

    def _animate_adjust(self, target_h: int, target_m: int, target_s: float, go_live: bool, step: int, token: int) -> None:
        if token != self.step_token:
            return
        m_tgt, h_tgt, _ = self._hand_coords(target_h, target_m, target_s)
        half = 18
        total = half * 2
        if step <= half:
            p = step / half
            nx = self.cur_min[0] + (m_tgt[0] - self.cur_min[0]) * p
            ny = self.cur_min[1] + (m_tgt[1] - self.cur_min[1]) * p
            self.canvas.coords(self.min_id, CX, CY, nx, ny)
            self._draw_guides(nx, ny, "endpoint")
            self._draw_cursor(nx, ny)
            if step == half:
                self.cur_min = [m_tgt[0], m_tgt[1]]
            self.job_id = self.root.after(int(26 / self.speed), lambda: self._animate_adjust(target_h, target_m, target_s, go_live, step + 1, token))
        elif step <= total:
            p = (step - half) / half
            nx = self.cur_hour[0] + (h_tgt[0] - self.cur_hour[0]) * p
            ny = self.cur_hour[1] + (h_tgt[1] - self.cur_hour[1]) * p
            self.canvas.coords(self.hour_id, CX, CY, nx, ny)
            self._draw_guides(nx, ny, "anchor")
            self._draw_cursor(nx, ny)
            if step == total:
                self.cur_hour = [h_tgt[0], h_tgt[1]]
            self.job_id = self.root.after(int(26 / self.speed), lambda: self._animate_adjust(target_h, target_m, target_s, go_live, step + 1, token))
        else:
            self._clear_guides()
            self._draw_cursor(500, 505)
            self.canvas.tag_raise(self.hub_id)
            if go_live:
                self.subtitle_var.set(f"완성! 현재 시각 {target_h:02d}:{target_m:02d} 실시간 시계 가동 중")
                self.job_id = self.root.after(700, self.start_live)
            else:
                self.subtitle_var.set(f"목표 시각 {target_h:02d}:{target_m:02d} 맞춤 완료")

    def _ensure_static_face(self) -> None:
        if self.bezel_id and self.min_id and self.hour_id and self.hub_id:
            return
        self._reset_artboard()
        self.bezel_id = self.canvas.create_oval(CX - R, CY - R, CX + R, CY + R, outline="#0a0a0a", width=3.5)
        for idx in range(12):
            ang = math.radians(idx * 30 - 90)
            nx = CX + R_NUM * math.cos(ang)
            ny = CY + R_NUM * math.sin(ang)
            self.num_ids.append(self.canvas.create_text(nx, ny, text=str(12 if idx == 0 else idx), fill="#111111", font=("Segoe UI", 21)))
        self.min_id = self.canvas.create_line(CX, CY, CX, CY - L_MIN, fill="#0a0a0a", width=4.4, capstyle="round")
        self.hour_id = self.canvas.create_line(CX, CY, CX, CY - L_HOUR, fill="#0a0a0a", width=4.6, capstyle="round")
        self.hub_id = self.canvas.create_oval(CX - 7, CY - 7, CX + 7, CY + 7, fill="#f3f3f3", outline="#0a0a0a", width=3.5)

    def start_live(self) -> None:
        token = self._cancel()
        self.mode = "live"
        self._ensure_static_face()
        self._clear_guides()
        if self.cursor_id:
            self.canvas.delete(self.cursor_id)
            self.cursor_id = None
        self._tick_live(token)

    def _tick_live(self, token: int) -> None:
        if token != self.step_token or self.mode != "live":
            return
        now = datetime.datetime.now()
        s = now.second + now.microsecond / 1_000_000.0
        m_pt, h_pt, s_pt = self._hand_coords(now.hour, now.minute, s)
        self.cur_min = list(m_pt)
        self.cur_hour = list(h_pt)
        self.canvas.coords(self.min_id, CX, CY, m_pt[0], m_pt[1])
        self.canvas.coords(self.hour_id, CX, CY, h_pt[0], h_pt[1])

        if self.show_second:
            if not self.sec_id:
                self.sec_id = self.canvas.create_line(CX, CY, s_pt[0], s_pt[1], fill="#e11d48", width=1.8, capstyle="round")
            else:
                self.canvas.coords(self.sec_id, CX, CY, s_pt[0], s_pt[1])
        elif self.sec_id:
            self.canvas.delete(self.sec_id)
            self.sec_id = None

        self.canvas.tag_raise(self.hub_id)
        self.subtitle_var.set(f"실시간 아날로그 시계 · {now:%Y-%m-%d %H:%M:%S}")
        self.job_id = self.root.after(50, lambda: self._tick_live(token))

    def toggle_second(self) -> None:
        self.show_second = not self.show_second
        if self.mode != "live":
            self.start_live()

    def on_command(self) -> None:
        text = self.cmd_entry.get().strip()
        if not text:
            return
        if re.search(r"다시|처음|그려|시연", text):
            self.start_replay()
            return
        if re.search(r"초침", text):
            self.toggle_second()
            return
        m_ko = re.search(r"(\d{1,2})\s*시(?:\s*(\d{1,2})\s*분|\s*(반))?", text)
        m_col = re.search(r"(\d{1,2})\s*:\s*(\d{1,2})", text)
        if m_ko or m_col:
            h = int((m_ko or m_col).group(1))
            if m_ko:
                m = 30 if m_ko.group(3) else (int(m_ko.group(2)) if m_ko.group(2) else 0)
            else:
                m = int(m_col.group(2))
            token = self._cancel()
            self.mode = "manual"
            self._ensure_static_face()
            self.subtitle_var.set(f'명령 실행: "{h}시 {m}분으로 맞춰줘"')
            self._animate_adjust(h, m, 0, False, 0, token)
            return
        if re.search(r"지금|현재|실시간|now", text, re.I):
            token = self._cancel()
            self.mode = "manual"
            self._ensure_static_face()
            now = datetime.datetime.now()
            self.subtitle_var.set(f'명령 실행: "지금 시간으로 맞춰줘" ({now:%H:%M})')
            self._animate_adjust(now.hour, now.minute, now.second, True, 0, token)
            return
        self.subtitle_var.set('지원 명령: "다시 그려줘", "지금 시간", "3시 25분", "초침"')


def main() -> None:
    root = tk.Tk()
    Hada StudioClockApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
