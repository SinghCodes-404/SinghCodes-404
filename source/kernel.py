"""Draw the screens of the kernel game and print its README text.

    python source/kernel.py JetBrainsMono-Regular.ttf JetBrainsMono-Bold.ttf
"""
import sys
from html import escape
from pathlib import Path

from drawing import (AMBER, GREEN, HERE, INK, MOODS, MOVES, Mono, Type, card, dotted, ground, penguin, solid, wrap)

FONT = Type(HERE / "Onest.woff2")
MONO, BOLD = Mono(sys.argv[1]), Mono(sys.argv[2])  # JetBrains Mono, regular and bold
OUT = HERE.parent / "kernel"
OUT.mkdir(parents=True, exist_ok=True)
CREAM, DIM = "#efeadb", "#9d9684"
COLOUR = {"out": CREAM, "dim": DIM, "err": "#ff8a5c", "ok": GREEN, "warn": AMBER}
USB, DISK = "root@archiso ~ #", "[root@archiso /]#"


def terminal(lines, x, y, width, size, lead):
    """A terminal whose commands type themselves and whose output then appears."""
    adv = size * .6
    height = lead * len(lines) + 30
    out = [f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="10" fill="{INK}"/>']
    ty, t, css = y + 15 + size, .5, []
    for i, (kind, text) in enumerate(lines):
        tx = x + 16
        if kind.startswith("cmd"):
            prompt = USB if kind == "cmd-usb" else DISK if kind == "cmd" else "$"
            typed = tx + (len(prompt) + 1) * adv
            w = len(text) * adv
            took = max(.4, len(text) * .055)
            out.append(f'<g class="l" style="animation-delay:{t - .1:.2f}s">' + BOLD.draw(prompt, tx, ty, size, 0, GREEN) + '</g>')
            out.append(MONO.draw(text, typed, ty, size, 0, CREAM))
            out.append(f'<g transform="translate({typed + w + 2:.1f} {ty - size:.1f})"><rect class="c" x="{-w - 2:.1f}" width="{w + 2:.1f}" height="{size * 1.3:.1f}" fill="{INK}" style="animation:c {took:.2f}s steps({len(text)}) {t:.2f}s both"/></g>'
                       f'<g transform="translate({typed:.1f} {ty - size:.1f})"><rect class="b" width="{adv * .9:.1f}" height="{size * 1.2:.1f}" fill="{CREAM}" style="--w:{w:.1f}px;animation:m {took:.2f}s steps({len(text)}) {t:.2f}s backwards,b {took + .3:.2f}s linear {t:.2f}s"/></g>')
            t += took + .45
        elif text:
            out.append(f'<g class="l" style="animation-delay:{t:.2f}s">' + MONO.draw(text, tx, ty, size, 0, COLOUR[kind]) + '</g>')
            t += .22
        else:
            t += .12
        ty += lead
    return "".join(out), height, t


CSS = MOODS + """
.l{animation:l .01s linear backwards}@keyframes l{from{opacity:0}}
.c{transform:scaleX(0)}@keyframes c{from{transform:none}}
.b{opacity:0;transform:translateX(var(--w))}@keyframes m{from{transform:none}}@keyframes b{from,to{opacity:1}}
"""


def later(words, t):
    return f'<g class="l" style="animation-delay:{t:.2f}s">{words}</g>'


def screen(name, lines, says, mood):
    assert all(len(t) + (len(USB if k == "cmd-usb" else DISK) + 1 if k.startswith("cmd") else 0) <= 47 for k, t in lines), name
    label = escape(says + " Terminal: " + " / ".join(t for _, t in lines if t), quote=True)
    # wide
    body, h, t = terminal(lines, 22, 22, 520, 17, 25)
    height = max(h + 44, 262)
    body, h, t = terminal(lines, 22, 22, 520, 17, 25)
    rows = wrap(says, 19)
    words = "".join(FONT.draw(r, 566, 52 + i * 25, 20, 750, INK, -.01) for i, r in enumerate(rows))
    ph = .165
    (OUT / f"{name}.svg").write_text(card(846, height, label, body + later(words, t) + solid(ph, 676, height - 18 - 830 * ph, mood, t), CSS))
    # phone
    body, h, t = terminal(lines, 10, 10, 380, 12.4, 19)
    rows = wrap(says, 21)
    need = max(118, 26 + 22 * len(rows))
    words = "".join(FONT.draw(r, 20, h + 44 + i * 22, 17.5, 750, INK, -.01) for i, r in enumerate(rows))
    (OUT / f"{name}-phone.svg").write_text(card(400, h + 10 + need, label, body + later(words, t) + solid(.125, 276, h + 10 + need - 8 - 830 * .125, mood, t), CSS))
    return f'''<picture>
  <source media="(max-width: 600px)" srcset="kernel/{name}-phone.svg">
  <img src="kernel/{name}.svg" width="100%" alt="{label}">
</picture>'''


def opening():
    lines = [("dim", "Loading Linux linux ..."), ("err", "error: file '/boot/vmlinuz-linux' not found."),
             ("dim", "Loading initial ramdisk ..."), ("err", "error: you need to load the kernel first."), ("", ""), ("warn", "Press any key to continue...")]
    label = "Gurpreet Singh. I deleted my only kernel, and my project is due tomorrow. Can you get my laptop to boot? The screen says: " + " ".join(t for _, t in lines)
    planet = lambda cx, top, r, w, h: dotted(ground(cx, top, r, w, h))
    body, h, t = terminal(lines, 36, 238, 500, 16.4, 24)
    wide = (planet(682, 384, 520, 846, 436) + "".join(FONT.draw(r, 36, 78 + 48 * i, 45, 800, INK, -.035) for i, r in enumerate(["I deleted my only", "kernel. My project", "is due tomorrow."])) + body
            + '<g class="p-panic">' + dotted(penguin(), "translate(560 61.6) scale(.34) translate(-190 0)") + '</g>')
    alive = CSS + MOVES.split("@media")[0].replace(" 6}", " infinite}").replace(" 84 ", " infinite ")
    (OUT / "start.svg").write_text(card(846, 436, escape(label, quote=True), wide, alive))
    body, h, t = terminal(lines, 12, 190, 376, 12.4, 19)
    phone = (planet(212, 598, 400, 400, 640) + "".join(FONT.draw(r, 22, 58 + 42 * i, 38, 800, INK, -.035) for i, r in enumerate(["I deleted my only", "kernel. My project", "is due tomorrow."])) + body
             + dotted(penguin(), "translate(110 346) scale(.267) translate(-190 0)"))
    (OUT / "start-phone.svg").write_text(card(400, 640, escape(label, quote=True), phone, alive))
    return f'''<picture>
  <source media="(max-width: 600px)" srcset="kernel/start-phone.svg">
  <img src="kernel/start.svg" width="100%" alt="{escape(label, quote=True)}">
</picture>'''


# Each step: picture, a line of text, then the choices. A choice with no next step is a dead end.
def step(name, lines, says, mood, text, choices=()):
    return dict(pic=screen(name, lines, says, mood), text=text, choices=choices)


END = step("6-boots", [("cmd", "exit"), ("cmd-usb", "reboot"), ("dim", ""), ("dim", "Loading Linux linux ..."), ("dim", "Loading initial ramdisk ..."),
     ("ok", "[  OK  ] Mounted /home."), ("ok", "[  OK  ] Reached target Graphical Interface."), ("", ""), ("out", "arch login: gurpreet"), ("ok", "Project: still there.")],
    "It boots!", "happy",
    "**You saved it.** Four moves: a live USB, `mount`, `arch-chroot`, `pacman -S linux`. This really happened to me. I got it back from a live USB too, and learned more about operating systems that night than I'd planned to.")

S4 = step("4-inside", [("cmd-usb", "arch-chroot /mnt"), ("cmd", "ls /boot"), ("out", "grub"), ("", ""), ("err", "# no vmlinuz-linux in here")],
    "You're inside my system now.", "work", "Same terminal, but now every command runs on my real disk. What's missing?", [
    ("git clone torvalds/linux && make", step("5-compile", [("cmd", "git clone .../torvalds/linux"), ("cmd", "cd linux && make"), ("dim", "  CC      init/main.o"), ("dim", "  CC      kernel/fork.o"), ("dim", "  CC      kernel/sched/core.o"), ("warn", "  ... thousands of files to go")],
        "Linus approves. The deadline doesn't.", "sad", "Building your own kernel does work. It just doesn't finish before morning on a laptop. **Try a faster way.**")),
    ("pacman -S linux", step("5-pacman", [("cmd", "pacman -S linux"), ("out", "(1/1) installing linux"), ("dim", ":: Running post-transaction hooks..."), ("dim", "(2/3) Updating linux initcpios..."), ("ok", "==> Image generation successful"), ("", ""), ("cmd", "ls /boot"), ("ok", "grub  initramfs-linux.img  vmlinuz-linux")],
        "There it is. A kernel.", "work", "One package, and the file is back. Only one thing left to do.", [("reboot", END)])),
    ])

S3 = step("3-mounted", [("cmd-usb", "mount /dev/nvme0n1p2 /mnt"), ("cmd-usb", "ls /mnt"), ("out", "bin  boot  etc  home  usr  var"), ("cmd-usb", "ls /mnt/home/gurpreet"), ("ok", "project-due-tomorrow")],
    "The project is still there.", "work", "My disk is open and nothing is lost. The system on it still can't start, though.", [
    ("reboot", step("4-reboot", [("cmd-usb", "reboot"), ("", ""), ("dim", "Loading Linux linux ..."), ("err", "error: file '/boot/vmlinuz-linux' not found."), ("err", "error: you need to load the kernel first.")],
        "Same screen as before.", "sad", "Looking at the disk didn't put a kernel on it. **Pick something else.**")),
    ("arch-chroot /mnt", S4),
    ])

S2 = step("2-usb", [("dim", "Arch Linux  (archiso)"), ("", ""), ("cmd-usb", "lsblk"), ("out", "sda            14.9G  live USB"), ("out", "nvme0n1       476.9G  disk"), ("out", "├─nvme0n1p1       1G  /boot/efi"), ("out", "└─nvme0n1p2   475.9G  everything I own")],
    "A working Linux, from a USB stick.", "work", "The laptop runs again, but from the stick. My own system is asleep on `nvme0n1p2`.", [
    ("pacman -S linux", step("3-wrong-disk", [("cmd-usb", "pacman -S linux"), ("out", "(1/1) installing linux"), ("cmd-usb", "reboot"), ("", ""), ("err", "error: file '/boot/vmlinuz-linux' not found.")],
        "Right command, wrong computer.", "sad", "That put the kernel on the live system, which forgets everything when it turns off. My disk never got it. **Try again.**")),
    ("mount /dev/nvme0n1p2 /mnt", S3),
    ("mkfs.ext4 /dev/nvme0n1p2", step("3-format", [("cmd-usb", "mkfs.ext4 /dev/nvme0n1p2"), ("dim", "Creating filesystem ..."), ("ok", "done"), ("cmd-usb", "ls /mnt"), ("err", "lost+found")],
        "Very clean. Also very empty.", "sad", "You formatted my disk. The project is gone, and so is everything else. **Let's pretend that didn't happen.**")),
    ])

START = dict(pic=opening(), text="**Can you get my laptop to boot?** Pick a move. It opens right here.", choices=[
    ("press any key", step("1-key", [("dim", "Loading Linux linux ..."), ("err", "error: file '/boot/vmlinuz-linux' not found."), ("dim", "Loading initial ramdisk ..."), ("err", "error: you need to load the kernel first."), ("", ""), ("warn", "Press any key to continue...")],
        "It wants another key.", "panic", "There is nothing to start, so it asks again. Forever. **Try something else.**")),
    ("boot from a live USB", S2),
    ("reinstall everything", step("1-reinstall", [("cmd-usb", "archinstall"), ("ok", "Installation completed."), ("cmd-usb", "reboot"), ("", ""), ("ok", "arch login: gurpreet"), ("cmd-x", "ls ~"), ("err", "(nothing)")],
        "It boots. The project is gone.", "sad", "Fresh system, empty home folder, same deadline. **There's a way to keep the files.**")),
])


def write(s):
    out = [s["pic"], "", s["text"], ""]
    for label, nxt in s["choices"]:
        code = f"<code>{escape(label)}</code>"
        out += [f"<details>", f"<summary><b>{code}</b></summary>", "<br>", "", *write(nxt), "</details>", ""]
    return out


print("\n".join(write(START)))
