from manim import *
import numpy as np

config.background_color = "#0d1117"
config.pixel_width = 1200
config.pixel_height = 320
config.frame_rate = 30
config.frame_width = 15.0
config.frame_height = 4.0


class ProfileBanner(Scene):
    def construct(self):
        # Subtle engineering grid matching GitHub dark canvas (#0d1117)
        grid = NumberPlane(
            x_range=[-8, 8, 1],
            y_range=[-2.5, 2.5, 1],
            background_line_style={
                "stroke_color": "#1e293b",
                "stroke_width": 1.0,
                "stroke_opacity": 0.45,
            },
            axis_config={
                "stroke_color": "#1e293b",
                "stroke_width": 1.0,
                "stroke_opacity": 0.45,
            },
        )
        self.add(grid)

        # Left visual emblem card: RF + Formal + AI Flow
        emblem_box = RoundedRectangle(
            width=3.2,
            height=2.6,
            corner_radius=0.28,
            fill_color="#111827",
            fill_opacity=0.95,
            stroke_color="#334155",
            stroke_width=2.0,
        ).move_to(np.array([-5.15, 0.0, 0.0]))

        # Coordinate axes inside emblem
        ax_x = Line(
            np.array([-6.45, -0.82, 0.0]),
            np.array([-3.85, -0.82, 0.0]),
            color="#475569",
            stroke_width=2.5,
        )
        ax_y = Line(
            np.array([-6.15, -1.05, 0.0]),
            np.array([-6.15, 1.05, 0.0]),
            color="#475569",
            stroke_width=2.5,
        )

        # 1) RF carrier wave (sky blue #38bdf8)
        rf_wave = ParametricFunction(
            lambda t: np.array([
                -6.15 + t * 2.15,
                -0.18 + 0.36 * np.sin(3.5 * np.pi * t) * np.exp(-0.5 * (t - 0.5) ** 2),
                0.0,
            ]),
            t_range=[0.0, 1.0, 0.02],
            color="#38bdf8",
            stroke_width=3.2,
        )

        # 2) ganitFlow S-curve (emerald #34d399)
        p0 = np.array([-6.15, -0.70, 0.0])
        c1 = np.array([-5.45, -0.70, 0.0])
        c2 = np.array([-5.25, 0.55, 0.0])
        p1 = np.array([-4.75, 0.25, 0.0])
        c3 = np.array([-4.35, 0.02, 0.0])
        c4 = np.array([-4.25, 0.85, 0.0])
        p2 = np.array([-3.95, 0.85, 0.0])

        s_curve = VGroup(
            CubicBezier(p0, c1, c2, p1, color="#34d399", stroke_width=5.0),
            CubicBezier(p1, c3, c4, p2, color="#34d399", stroke_width=5.0),
        )

        # 3) Verification nodes (amber #fbbf24 + emerald #34d399)
        node_mid = Dot(p1, radius=0.11, color="#fbbf24").set_stroke("#0d1117", width=2.5)
        node_end = Dot(p2, radius=0.095, color="#34d399").set_stroke("#0d1117", width=2.0)

        # Right-side typography
        name = Text(
            "Lakshya Varshney",
            font="Segoe UI",
            weight=BOLD,
            font_size=54,
            color="#f8fafc",
        )
        pillars = Text(
            "RF Hardware  ·  Formal Verification  ·  Local-First AI",
            font="Segoe UI",
            weight=MEDIUM,
            font_size=26,
            color="#38bdf8",
        )
        stack_line = Text(
            "COEP E&TC  |  ganitFlow  |  LogiSAT  |  CSAT-2  |  Lean 4",
            font="Consolas",
            font_size=20,
            color="#94a3b8",
        )

        text_group = VGroup(name, pillars, stack_line).arrange(
            DOWN, aligned_edge=LEFT, buff=0.24
        )
        text_group.next_to(emblem_box, RIGHT, buff=0.65)
        text_group.shift(UP * 0.02)

        # Accent underline bar under name
        accent_bar = Line(
            start=name.get_corner(DL) + DOWN * 0.10,
            end=name.get_corner(DL) + RIGHT * 2.6 + DOWN * 0.10,
            color="#34d399",
            stroke_width=3.5,
        )

        # Smooth entrance -> hold -> clean subtle loop reset
        self.play(
            FadeIn(emblem_box, scale=0.95),
            Create(ax_x),
            Create(ax_y),
            FadeIn(name, shift=RIGHT * 0.25),
            run_time=0.55,
            rate_func=smooth,
        )
        self.play(
            Create(rf_wave),
            Create(s_curve),
            Create(accent_bar),
            FadeIn(pillars, shift=UP * 0.12),
            run_time=0.95,
            rate_func=smooth,
        )
        self.play(
            GrowFromCenter(node_mid),
            GrowFromCenter(node_end),
            FadeIn(stack_line, shift=UP * 0.1),
            run_time=0.55,
            rate_func=smooth,
        )
        self.play(
            Indicate(node_mid, color="#fde68a", scale_factor=1.25),
            Indicate(node_end, color="#6ee7b7", scale_factor=1.25),
            run_time=0.75,
        )
        self.wait(1.7)
