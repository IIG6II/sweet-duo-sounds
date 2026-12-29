# Sweet Duo sounds

System sounds made of soft glass notes, to go with the [Sweet Duo theme](https://github.com/IIG6II/sweet-duo-theme). **Sweet Day** is brighter and higher. **Sweet Night** is lower, rounder and quieter.

There are sounds for logging in and out, notifications, warnings, plugging things in, the battery, emptying the trash and more. You can listen to them in the `SweetDay/stereo` and `SweetNight/stereo` folders.

## Install

```bash
git clone https://github.com/IIG6II/sweet-duo-sounds.git
```

```bash
bash sweet-duo-sounds/install.sh
```

Then choose **Sweet Day** or **Sweet Night** in System Settings, under Sounds.

If you use the Sweet Duo theme and want the sounds to swap with it, also run `bash sweet-duo-sounds/sound_follow.sh install`. Take it off with `sound_follow.sh remove`.

To remove the sounds, run `bash install.sh remove`.

## Change them

`build_sounds.py` makes every sound from a list of notes at the top of the file. Change the notes, run it, and the new sounds go straight into your sound themes. It needs Python 3, NumPy and `ffmpeg`.

## Who made this

I'm Mark. I'm a creative person who comes up with ideas, and I have no coding knowledge at all. I knew exactly what I wanted my desktop to look and feel like, so I described it and used AI (Claude, by Anthropic) to help make it all.

## Please make it better

All I wanted was to take what I was thinking of and bring it to life. Now I'd love for others to better it.

- Found a problem? [Open an issue](https://github.com/IIG6II/sweet-duo-sounds/issues) and say what happened, which distro you use and which Plasma version.
- Know how to fix or improve something? Pull requests are very welcome, big or small.
- Want to take it somewhere new? Fork it and go for it. I'd love to see what you make.

Because I don't code, I may need a fix explained in plain words, and I may be slow to answer technical questions. Please be patient with me.

## The rest of the set

- [island-menu](https://github.com/IIG6II/island-menu): the app menu
- [glowing-dot](https://github.com/IIG6II/glowing-dot): background apps and notifications
- [island-quick-settings](https://github.com/IIG6II/island-quick-settings): Wi-Fi, sound, brightness and more in one button
- [room-lights](https://github.com/IIG6II/room-lights): every light in the room moving together
- [sweet-duo-theme](https://github.com/IIG6II/sweet-duo-theme): the day and night theme
- [sweet-duo-wallpapers](https://github.com/IIG6II/sweet-duo-wallpapers): the wallpapers, also across several screens
- [plasma-login-fingerprint](https://github.com/IIG6II/plasma-login-fingerprint): password or finger on the login screen

## Credits and licence

Idea and design by Mark. Built with Claude, by Anthropic.

Free to use, change and share under the [GNU GPL, version 3 or later](LICENSE). It comes with no warranty.
