# Hi, I'm Gurpreet

I like understanding how things work, then building something with it. I'm a second-year computer science student at Chandigarh University, working on AI engineering, ML systems and software development.

I'm looking for a software development internship for summer 2027.

[LinkedIn](https://www.linkedin.com/in/gurpreet-singh-7b033631a/) · [Email](mailto:gurpreet.thatsingh@gmail.com) · [Website](https://gurpreetsingh-dev.vercel.app)

<picture>
  <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/SinghCodes-404/SinghCodes-404/sky/sky-phone.svg">
  <img src="https://raw.githubusercontent.com/SinghCodes-404/SinghCodes-404/sky/sky.svg" width="100%" alt="My last year on GitHub as a night sky. Every star is a day I contributed, and a penguin on an office chair flies from star to star.">
</picture>

## What I've built

### [AEGIS](https://github.com/SinghCodes-404/aegis-flood-rescue)

Plans which people each rescue team should pick up first when a river floods Tokyo. You can send the teams yourself and try to beat the algorithm.

<p><a href="https://github.com/SinghCodes-404/aegis-flood-rescue">
<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="pictures/aegis.webp">
  <img src="pictures/aegis-moving.webp" width="100%" alt="Flood water spreads across a map of Tokyo while rescue teams collect people and the number still waiting falls.">
</picture>
</a></p>

If the forecast of which roads will close is right, it brings in 25 to 31% more people than always going to the nearest group. Tested on four simulated floods.<br>
<sub>Python, FastAPI, PostgreSQL, TypeScript, React, Docker</sub>

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/SinghCodes-404/sentinel-money-trail"><img src="pictures/sentinel.webp" width="100%" alt="Stolen money flowing from four victims, through four accounts, to one person."></a>
<p><b><a href="https://github.com/SinghCodes-404/sentinel-money-trail">SENTINEL</a></b><br>
Follows stolen money from one bank account to the next and works out how much belongs to each victim. Started as a four-person hackathon project.<br>
<sub>The case shown is invented.</sub></p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/SinghCodes-404/smart-waste-dashboard"><img src="pictures/smart-waste.webp" width="100%" alt="Map of Chandigarh with bins coloured by how full they are and two trucks on their routes."></a>
<p><b><a href="https://github.com/SinghCodes-404/smart-waste-dashboard">Smart Waste</a></b><br>
Shows which waste bins in Chandigarh are filling up and plans the truck routes to empty them.<br>
<sub>The roads are real, the bins and trucks are simulated.</sub></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/SinghCodes-404/red-pen-scam-detector"><img src="pictures/red-pen.webp" width="100%" alt="A fake bank message with the suspicious words underlined in red, under the heading: This looks like a scam."></a>
<p><b><a href="https://github.com/SinghCodes-404/red-pen-scam-detector">Red Pen</a></b><br>
Checks a suspicious message or link and explains the signs of a scam, in English, Hindi and Hinglish.</p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/SinghCodes-404/rail-reserve"><img src="pictures/rail-reserve.webp" width="100%" alt="A blue sleeper coach with a passenger name on each berth, and people waiting on the platform."></a>
<p><b><a href="https://github.com/SinghCodes-404/rail-reserve">RailReserve</a></b><br>
A train booking site where cancelling a ticket moves the next passengers up the waiting list.</p>
</td>
</tr>
</table>

### Smaller things

- **[Photo Location Stamp](https://github.com/SinghCodes-404/photo-location-stamp)** puts a small map and the place on your photos. [Try it in your browser](https://singhcodes-404.github.io/photo-location-stamp/).
- **[Glass Island](https://github.com/SinghCodes-404/glass-island)** is a Dynamic Island for Windows: music, calendar and a focus timer at the top of the screen.
- **[Firefighting Robot Car](https://github.com/SinghCodes-404/firefighting-robot-car)** is my first-semester Arduino car, designed to find a flame and spray it.
- **[Arduino Lab Builds](https://github.com/SinghCodes-404/arduino-lab-builds)** has a digital clock and a passcode lock from my college labs.
- **[hyprland-dotfiles](https://github.com/SinghCodes-404/hyprland-dotfiles)** is my Arch desktop.

### One more thing

I use Arch, and I once deleted my only kernel the night before a project was due.

<details>
<summary><b>Think you could get the laptop to boot?</b></summary>
<br>

<picture>
  <source media="(max-width: 600px)" srcset="kernel/start-phone.svg">
  <img src="kernel/start.svg" width="100%" alt="Gurpreet Singh. I deleted my only kernel, and my project is due tomorrow. Can you get my laptop to boot? The screen says: Loading Linux linux ... error: file &#x27;/boot/vmlinuz-linux&#x27; not found. Loading initial ramdisk ... error: you need to load the kernel first.  Press any key to continue...">
</picture>

**Can you get my laptop to boot?** Pick a move. It opens right here.

<details>
<summary><b><code>press any key</code></b></summary>
<br>

<picture>
  <source media="(max-width: 600px)" srcset="kernel/1-key-phone.svg">
  <img src="kernel/1-key.svg" width="100%" alt="It wants another key. Terminal: Loading Linux linux ... / error: file &#x27;/boot/vmlinuz-linux&#x27; not found. / Loading initial ramdisk ... / error: you need to load the kernel first. / Press any key to continue...">
</picture>

There is nothing to start, so it asks again. Forever. **Try something else.**

</details>

<details>
<summary><b><code>boot from a live USB</code></b></summary>
<br>

<picture>
  <source media="(max-width: 600px)" srcset="kernel/2-usb-phone.svg">
  <img src="kernel/2-usb.svg" width="100%" alt="A working Linux, from a USB stick. Terminal: Arch Linux  (archiso) / lsblk / sda            14.9G  live USB / nvme0n1       476.9G  disk / ├─nvme0n1p1       1G  /boot/efi / └─nvme0n1p2   475.9G  everything I own">
</picture>

The laptop runs again, but from the stick. My own system is asleep on `nvme0n1p2`.

<details>
<summary><b><code>pacman -S linux</code></b></summary>
<br>

<picture>
  <source media="(max-width: 600px)" srcset="kernel/3-wrong-disk-phone.svg">
  <img src="kernel/3-wrong-disk.svg" width="100%" alt="Right command, wrong computer. Terminal: pacman -S linux / (1/1) installing linux / reboot / error: file &#x27;/boot/vmlinuz-linux&#x27; not found.">
</picture>

That put the kernel on the live system, which forgets everything when it turns off. My disk never got it. **Try again.**

</details>

<details>
<summary><b><code>mount /dev/nvme0n1p2 /mnt</code></b></summary>
<br>

<picture>
  <source media="(max-width: 600px)" srcset="kernel/3-mounted-phone.svg">
  <img src="kernel/3-mounted.svg" width="100%" alt="The project is still there. Terminal: mount /dev/nvme0n1p2 /mnt / ls /mnt / bin  boot  etc  home  usr  var / ls /mnt/home/gurpreet / project-due-tomorrow">
</picture>

My disk is open and nothing is lost. The system on it still can't start, though.

<details>
<summary><b><code>reboot</code></b></summary>
<br>

<picture>
  <source media="(max-width: 600px)" srcset="kernel/4-reboot-phone.svg">
  <img src="kernel/4-reboot.svg" width="100%" alt="Same screen as before. Terminal: reboot / Loading Linux linux ... / error: file &#x27;/boot/vmlinuz-linux&#x27; not found. / error: you need to load the kernel first.">
</picture>

Looking at the disk didn't put a kernel on it. **Pick something else.**

</details>

<details>
<summary><b><code>arch-chroot /mnt</code></b></summary>
<br>

<picture>
  <source media="(max-width: 600px)" srcset="kernel/4-inside-phone.svg">
  <img src="kernel/4-inside.svg" width="100%" alt="You&#x27;re inside my system now. Terminal: arch-chroot /mnt / ls /boot / grub / # no vmlinuz-linux in here">
</picture>

Same terminal, but now every command runs on my real disk. What's missing?

<details>
<summary><b><code>git clone torvalds/linux &amp;&amp; make</code></b></summary>
<br>

<picture>
  <source media="(max-width: 600px)" srcset="kernel/5-compile-phone.svg">
  <img src="kernel/5-compile.svg" width="100%" alt="Linus approves. The deadline doesn&#x27;t. Terminal: git clone .../torvalds/linux / cd linux &amp;&amp; make /   CC      init/main.o /   CC      kernel/fork.o /   CC      kernel/sched/core.o /   ... thousands of files to go">
</picture>

Building your own kernel does work. It just doesn't finish before morning on a laptop. **Try a faster way.**

</details>

<details>
<summary><b><code>pacman -S linux</code></b></summary>
<br>

<picture>
  <source media="(max-width: 600px)" srcset="kernel/5-pacman-phone.svg">
  <img src="kernel/5-pacman.svg" width="100%" alt="There it is. A kernel. Terminal: pacman -S linux / (1/1) installing linux / :: Running post-transaction hooks... / (2/3) Updating linux initcpios... / ==&gt; Image generation successful / ls /boot / grub  initramfs-linux.img  vmlinuz-linux">
</picture>

One package, and the file is back. Only one thing left to do.

<details>
<summary><b><code>reboot</code></b></summary>
<br>

<picture>
  <source media="(max-width: 600px)" srcset="kernel/6-boots-phone.svg">
  <img src="kernel/6-boots.svg" width="100%" alt="It boots! Terminal: exit / reboot / Loading Linux linux ... / Loading initial ramdisk ... / [  OK  ] Mounted /home. / [  OK  ] Reached target Graphical Interface. / arch login: gurpreet / Project: still there.">
</picture>

**You saved it.** Four moves: a live USB, `mount`, `arch-chroot`, `pacman -S linux`. This really happened to me. I got it back from a live USB too, and learned more about operating systems that night than I'd planned to.

</details>

</details>

</details>

</details>

<details>
<summary><b><code>mkfs.ext4 /dev/nvme0n1p2</code></b></summary>
<br>

<picture>
  <source media="(max-width: 600px)" srcset="kernel/3-format-phone.svg">
  <img src="kernel/3-format.svg" width="100%" alt="Very clean. Also very empty. Terminal: mkfs.ext4 /dev/nvme0n1p2 / Creating filesystem ... / done / ls /mnt / lost+found">
</picture>

You formatted my disk. The project is gone, and so is everything else. **Let's pretend that didn't happen.**

</details>

</details>

<details>
<summary><b><code>reinstall everything</code></b></summary>
<br>

<picture>
  <source media="(max-width: 600px)" srcset="kernel/1-reinstall-phone.svg">
  <img src="kernel/1-reinstall.svg" width="100%" alt="It boots. The project is gone. Terminal: archinstall / Installation completed. / reboot / arch login: gurpreet / ls ~ / (nothing)">
</picture>

Fresh system, empty home folder, same deadline. **There's a way to keep the files.**

</details>


</details>
