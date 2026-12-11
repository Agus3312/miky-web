# -*- coding: utf-8 -*-
"""Dibuja og.png y og-icon.png solo con la libreria estandar (sin texto)."""
import zlib, struct

def png(path, w, h, px):
    raw = b"".join(b"\x00" + bytes(px[y * w * 3:(y + 1) * w * 3]) for y in range(h))
    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
    open(path, "wb").write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
                           + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))

class Canvas:
    def __init__(s, w, h, bg):
        s.w, s.h = w, h
        s.px = bytearray(bytes(bg) * (w * h))
    def rect(s, x0, y0, x1, y1, c):
        x0, y0, x1, y1 = max(0, int(x0)), max(0, int(y0)), min(s.w, int(x1)), min(s.h, int(y1))
        if x1 <= x0 or y1 <= y0: return
        row = bytes(c) * (x1 - x0)
        for y in range(y0, y1):
            i = (y * s.w + x0) * 3
            s.px[i:i + len(row)] = row
    def line(s, x0, y0, x1, y1, t, c):
        n = int(abs(x1 - x0))
        for i in range(0, n, 2):
            x = x0 + i; y = y0 + (y1 - y0) * i / max(n, 1)
            s.rect(x, y - t / 2, x + 2, y + t / 2, c)
    def save(s, path):
        png(path, s.w, s.h, s.px)

G = (36, 40, 44); B = (199, 196, 188); BL = (29, 95, 191); H = (230, 228, 223)

def mark(c, ox, oy, u):
    for r, row in enumerate([[(0, 19), (21, 19)], [(0, 9), (11, 18), (31, 9)], [(0, 19), (21, 19)]]):
        for x, w in row:
            c.rect(ox + x * u, oy + r * 10 * u, ox + (x + w) * u, oy + (r * 10 + 8) * u, B)
    c.line(ox - u, oy + 15 * u, ox + 41 * u, oy + 13 * u, max(2, 1.8 * u), BL)

def make(out):
    c = Canvas(1200, 630, H)
    c.rect(0, 0, 1200, 250, G)
    mark(c, 80, 70, 6.5)
    y = 300
    for r in range(4):
        x = 0 if r % 2 == 0 else -100
        while x < 1200:
            c.rect(x + 6, y + r * 82, x + 194, y + r * 82 + 74, B); x += 200
    c.line(0, 380, 1200, 374, 5, BL)
    c.save(out + "/og.png")
    i = Canvas(512, 512, G)
    mark(i, 40, 120, 10.6)
    i.save(out + "/og-icon.png")
