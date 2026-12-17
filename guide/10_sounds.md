# 10. Sounds

ACUI has one sound: `sounds/find_target.wav`, the default alert of `Find Target`. It plays when the watch finds a new target and `Sound Alert` is on, at the `Alert Volume`; `Test` plays it too.

- The player can choose another sound with `Choose Sound...`: a 16-bit PCM WAV file, mono or stereo, 8 to 48 kHz, up to 10 seconds and 1 MiB. Keep a copy of it with the player's own saved data, not in the interface's folder, so the alert still plays when the original file moves. `Use Default` goes back to the chime.
- Every other sound the interface makes (a button press, an item moving, a spell) is the game's own, played by the client as it already does.
