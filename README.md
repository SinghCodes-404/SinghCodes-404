<picture>
  <source media="(max-width: 600px)" srcset="play/rescue/start-phone.svg">
  <img src="play/rescue/start.svg" width="100%" alt="Gurpreet Singh. I deleted my only kernel, and my project is due tomorrow. Can you get my laptop to boot? The screen says: Loading Linux linux ... error: file &#x27;/boot/vmlinuz-linux&#x27; not found. Loading initial ramdisk ... error: you need to load the kernel first.  Press any key to continue...">
</picture>

**Can you get my laptop to boot?** Pick a move. It opens right here.

<details>
<summary><b><code>press any key</code></b></summary>
<br>

<picture>
  <source media="(max-width: 600px)" srcset="play/rescue/1-key-phone.svg">
  <img src="play/rescue/1-key.svg" width="100%" alt="It wants another key. Terminal: Loading Linux linux ... / error: file &#x27;/boot/vmlinuz-linux&#x27; not found. / Loading initial ramdisk ... / error: you need to load the kernel first. / Press any key to continue...">
</picture>

There is nothing to start, so it asks again. Forever. **Try something else.**

</details>

<details>
<summary><b><code>boot from a live USB</code></b></summary>
<br>

<picture>
  <source media="(max-width: 600px)" srcset="play/rescue/2-usb-phone.svg">
  <img src="play/rescue/2-usb.svg" width="100%" alt="A working Linux, from a USB stick. Terminal: Arch Linux  (archiso) / lsblk / sda            14.9G  live USB / nvme0n1       476.9G  disk / ├─nvme0n1p1       1G  /boot/efi / └─nvme0n1p2   475.9G  everything I own">
</picture>

The laptop runs again, but from the stick. My own system is asleep on `nvme0n1p2`.

<details>
<summary><b><code>pacman -S linux</code></b></summary>
<br>

<picture>
  <source media="(max-width: 600px)" srcset="play/rescue/3-wrong-disk-phone.svg">
  <img src="play/rescue/3-wrong-disk.svg" width="100%" alt="Right command, wrong computer. Terminal: pacman -S linux / (1/1) installing linux / reboot / error: file &#x27;/boot/vmlinuz-linux&#x27; not found.">
</picture>

That put the kernel on the live system, which forgets everything when it turns off. My disk never got it. **Try again.**

</details>

<details>
<summary><b><code>mount /dev/nvme0n1p2 /mnt</code></b></summary>
<br>

<picture>
  <source media="(max-width: 600px)" srcset="play/rescue/3-mounted-phone.svg">
  <img src="play/rescue/3-mounted.svg" width="100%" alt="The project is still there. Terminal: mount /dev/nvme0n1p2 /mnt / ls /mnt / bin  boot  etc  home  usr  var / ls /mnt/home/gurpreet / project-due-tomorrow">
</picture>

My disk is open and nothing is lost. The system on it still can't start, though.

<details>
<summary><b><code>reboot</code></b></summary>
<br>

<picture>
  <source media="(max-width: 600px)" srcset="play/rescue/4-reboot-phone.svg">
  <img src="play/rescue/4-reboot.svg" width="100%" alt="Same screen as before. Terminal: reboot / Loading Linux linux ... / error: file &#x27;/boot/vmlinuz-linux&#x27; not found. / error: you need to load the kernel first.">
</picture>

Looking at the disk didn't put a kernel on it. **Pick something else.**

</details>

<details>
<summary><b><code>arch-chroot /mnt</code></b></summary>
<br>

<picture>
  <source media="(max-width: 600px)" srcset="play/rescue/4-inside-phone.svg">
  <img src="play/rescue/4-inside.svg" width="100%" alt="You&#x27;re inside my system now. Terminal: arch-chroot /mnt / ls /boot / grub / # no vmlinuz-linux in here">
</picture>

Same terminal, but now every command runs on my real disk. What's missing?

<details>
<summary><b><code>git clone torvalds/linux &amp;&amp; make</code></b></summary>
<br>

<picture>
  <source media="(max-width: 600px)" srcset="play/rescue/5-compile-phone.svg">
  <img src="play/rescue/5-compile.svg" width="100%" alt="Linus approves. The deadline doesn&#x27;t. Terminal: git clone .../torvalds/linux / cd linux &amp;&amp; make /   CC      init/main.o /   CC      kernel/fork.o /   CC      kernel/sched/core.o /   ... thousands of files to go">
</picture>

Building your own kernel does work. It just doesn't finish before morning on a laptop. **Try a faster way.**

</details>

<details>
<summary><b><code>pacman -S linux</code></b></summary>
<br>

<picture>
  <source media="(max-width: 600px)" srcset="play/rescue/5-pacman-phone.svg">
  <img src="play/rescue/5-pacman.svg" width="100%" alt="There it is. A kernel. Terminal: pacman -S linux / (1/1) installing linux / :: Running post-transaction hooks... / (2/3) Updating linux initcpios... / ==&gt; Image generation successful / ls /boot / grub  initramfs-linux.img  vmlinuz-linux">
</picture>

One package, and the file is back. Only one thing left to do.

<details>
<summary><b><code>reboot</code></b></summary>
<br>

<picture>
  <source media="(max-width: 600px)" srcset="play/rescue/6-boots-phone.svg">
  <img src="play/rescue/6-boots.svg" width="100%" alt="It boots! Terminal: exit / reboot / Loading Linux linux ... / Loading initial ramdisk ... / [  OK  ] Mounted /home. / [  OK  ] Reached target Graphical Interface. / arch login: gurpreet / Project: still there.">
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
  <source media="(max-width: 600px)" srcset="play/rescue/3-format-phone.svg">
  <img src="play/rescue/3-format.svg" width="100%" alt="Very clean. Also very empty. Terminal: mkfs.ext4 /dev/nvme0n1p2 / Creating filesystem ... / done / ls /mnt / lost+found">
</picture>

You formatted my disk. The project is gone, and so is everything else. **Let's pretend that didn't happen.**

</details>

</details>

<details>
<summary><b><code>reinstall everything</code></b></summary>
<br>

<picture>
  <source media="(max-width: 600px)" srcset="play/rescue/1-reinstall-phone.svg">
  <img src="play/rescue/1-reinstall.svg" width="100%" alt="It boots. The project is gone. Terminal: archinstall / Installation completed. / reboot / arch login: gurpreet / ls ~ / (nothing)">
</picture>

Fresh system, empty home folder, same deadline. **There's a way to keep the files.**

</details>

## Hi, I'm Gurpreet

I like understanding how things work, then building something with it. I'm a second-year computer science student at Chandigarh University, working on AI engineering, ML systems and software development. I'm looking for a software development internship for summer 2027.

[My website](https://gurpreetsingh-dev.vercel.app) · [LinkedIn](https://www.linkedin.com/in/gurpreet-singh-7b033631a/) · [Email](mailto:gurpreet.thatsingh@gmail.com)

<picture>
  <source media="(max-width: 600px)" srcset="sky/sky-phone.svg">
  <img src="sky/sky.svg" width="100%" alt="My last year on GitHub as a night sky. Every star is a day I contributed, and a penguin on an office chair flies from star to star.">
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

<details>
<summary><b>Play a tiny version:</b> one rescue team, four places, and the river is coming in</summary>
<br>

<picture>
  <source media="(max-width: 600px)" srcset="play/flood/map-phone.svg">
  <img src="play/flood/map.svg" width="100%" alt="Map of an invented town at 0:00. 0 of 116 people are safe.">
</picture>

**One rescue team, four places, and the river is coming in.** Where do you send them first?

<details>
<summary><b>School</b>: 34 people, 11 min away</summary>
<br>

<picture>
  <source media="(max-width: 600px)" srcset="play/flood/maps-phone.svg">
  <img src="play/flood/maps.svg" width="100%" alt="Map of an invented town at 0:22. 34 of 116 people are safe.">
</picture>

It's 0:22. **Where does the team go next?**

<details>
<summary><b>Market</b>: 16 people, 10 min away</summary>
<br>

<picture>
  <source media="(max-width: 600px)" srcset="play/flood/mapsm-phone.svg">
  <img src="play/flood/mapsm.svg" width="100%" alt="Map of an invented town at 0:42. 50 of 116 people are safe.">
</picture>

It's 0:42. **Where does the team go next?**

<details>
<summary><b>Temple</b>: 12 people, 26 min away</summary>
<br>

<picture>
  <source media="(max-width: 600px)" srcset="play/flood/mapsmt-phone.svg">
  <img src="play/flood/mapsmt.svg" width="100%" alt="Map of an invented town at 1:34. 62 of 116 people are safe.">
</picture>

**62 safe.** The best plan gets 104 out. Close the choices and try another order.

</details>

<details>
<summary><b>Old town</b>: 54 people, 29 min away</summary>
<br>

<picture>
  <source media="(max-width: 600px)" srcset="play/flood/mapsmo-phone.svg">
  <img src="play/flood/mapsmo.svg" width="100%" alt="Map of an invented town at 1:40. 104 of 116 people are safe.">
</picture>

**104 safe. That's the best anyone can do here.** You left the small, slow trip for last and it paid off.

</details>

</details>

<details>
<summary><b>Temple</b>: 12 people, 26 min away</summary>
<br>

<picture>
  <source media="(max-width: 600px)" srcset="play/flood/mapst-phone.svg">
  <img src="play/flood/mapst.svg" width="100%" alt="Map of an invented town at 1:14. 46 of 116 people are safe.">
</picture>

**46 safe.** The best plan gets 104 out. Close the choices and try another order.

</details>

<details>
<summary><b>Old town</b>: 54 people, 29 min away</summary>
<br>

<picture>
  <source media="(max-width: 600px)" srcset="play/flood/mapso-phone.svg">
  <img src="play/flood/mapso.svg" width="100%" alt="Map of an invented town at 1:20. 88 of 116 people are safe.">
</picture>

**88 safe.** The best plan gets 104 out. Close the choices and try another order.

</details>

</details>

<details>
<summary><b>Market</b>: 16 people, 10 min away</summary>
<br>

<picture>
  <source media="(max-width: 600px)" srcset="play/flood/mapm-phone.svg">
  <img src="play/flood/mapm.svg" width="100%" alt="Map of an invented town at 0:20. 16 of 116 people are safe.">
</picture>

It's 0:20. **Where does the team go next?**

<details>
<summary><b>Temple</b>: 12 people, 26 min away</summary>
<br>

<picture>
  <source media="(max-width: 600px)" srcset="play/flood/mapmt-phone.svg">
  <img src="play/flood/mapmt.svg" width="100%" alt="Map of an invented town at 1:12. 28 of 116 people are safe.">
</picture>

**28 safe.** The best plan gets 104 out. Close the choices and try another order.

</details>

<details>
<summary><b>Old town</b>: 54 people, 29 min away</summary>
<br>

<picture>
  <source media="(max-width: 600px)" srcset="play/flood/mapmo-phone.svg">
  <img src="play/flood/mapmo.svg" width="100%" alt="Map of an invented town at 1:18. 70 of 116 people are safe.">
</picture>

**70 safe.** The best plan gets 104 out. Close the choices and try another order.

</details>

</details>

<details>
<summary><b>Temple</b>: 12 people, 26 min away</summary>
<br>

<picture>
  <source media="(max-width: 600px)" srcset="play/flood/mapt-phone.svg">
  <img src="play/flood/mapt.svg" width="100%" alt="Map of an invented town at 0:52. 12 of 116 people are safe.">
</picture>

It's 0:52. **Where does the team go next?**

<details>
<summary><b>Old town</b>: 54 people, 29 min away</summary>
<br>

<picture>
  <source media="(max-width: 600px)" srcset="play/flood/mapto-phone.svg">
  <img src="play/flood/mapto.svg" width="100%" alt="Map of an invented town at 1:50. 66 of 116 people are safe.">
</picture>

**66 safe.** The best plan gets 104 out. Close the choices and try another order.

</details>

</details>

<details>
<summary><b>Old town</b>: 54 people, 29 min away</summary>
<br>

<picture>
  <source media="(max-width: 600px)" srcset="play/flood/mapo-phone.svg">
  <img src="play/flood/mapo.svg" width="100%" alt="Map of an invented town at 0:58. 54 of 116 people are safe.">
</picture>

**54 safe.** The best plan gets 104 out. Close the choices and try another order.

</details>

</details>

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
