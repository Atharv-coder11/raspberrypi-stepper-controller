# Raspberry Pi Stepper Motor Controller

A web-based dashboard to control a stepper motor over Wi-Fi from a
Raspberry Pi, with live position feedback (steps, degrees, revolutions).
Built with Flask + `RPi.GPIO`, driving the motor through a STEP/DIR
driver board (A4988, DRV8825, or similar).

## How it works

```
 browser (any device on Wi-Fi)
     |  HTTP requests
     v
 Flask server (app.py) on the Raspberry Pi
     |
     v
 motor/driver.py  ── pulses STEP/DIR pins ──>  driver board ──> stepper motor
     |
     v
 motor/position.py  (tracks live position, read back by the dashboard)
```

The dashboard polls `/api/position` twice a second and shows live
degrees/steps/revolutions, while Forward/Reverse buttons POST to
`/api/move` with a step count and speed.

## Hardware

- Raspberry Pi (any model with GPIO)
- Stepper motor (e.g. NEMA17)
- STEP/DIR driver board (A4988, DRV8825, etc.)
- External motor power supply matching your motor's voltage/current

## Wiring (BCM numbering, matches `config.py` defaults)

| Driver pin | Raspberry Pi GPIO |
|------------|--------------------|
| STEP       | GPIO 20            |
| DIR        | GPIO 21            |
| ENABLE     | GPIO 16            |
| GND        | GND                |

Motor coils connect to the driver board's motor outputs, and the
driver's motor power input connects to your external supply — not the
Pi's 5V rail.

## Setup

1. Install dependencies (on the Raspberry Pi):
   ```bash
   pip install -r requirements.txt
   ```
   `RPi.GPIO` only installs on a real Pi — running `app.py` on a regular
   PC still works, it just simulates motor movement instead of driving
   real GPIO pins (handy for testing the dashboard UI without hardware).

2. Edit [`config.py`](config.py) to match your wiring and motor:
   - `STEP_PIN` / `DIR_PIN` / `ENABLE_PIN`
   - `STEPS_PER_REV` — your motor's steps per revolution
   - `MICROSTEPPING` — match your driver's jumper settings

3. Run the server:
   ```bash
   python app.py
   ```

4. Open the dashboard from any device on the same Wi-Fi network:
   ```
   http://<raspberry-pi-ip>:5000
   ```
   Find your Pi's IP with `hostname -I` on the Pi itself.

## API

| Endpoint         | Method | Body                          | Description                    |
|-------------------|--------|--------------------------------|---------------------------------|
| `/api/position`   | GET    | –                              | Current steps/degrees/revolutions |
| `/api/move`       | POST   | `{"steps": 200, "speed": 400}` | Move N steps at given speed     |
| `/api/reset`      | POST   | –                               | Reset position counter to 0     |

## Project structure

```
raspberrypi-stepper-controller/
├── README.md
├── requirements.txt
├── config.py              # pins, motor specs, server settings
├── app.py                 # Flask server + API routes
├── motor/
│   ├── driver.py          # GPIO STEP/DIR pulsing
│   └── position.py        # thread-safe live position tracking
├── templates/
│   └── index.html         # dashboard page
└── static/
    ├── style.css
    └── app.js
```

## Notes / tuning tips

- If the motor stalls or skips steps, lower `speed` in the dashboard —
  acceleration isn't implemented here, so very high speeds can miss
  steps at motor start.
- `position.py` tracks position in memory only — it resets to 0 on
  restart. Add persistence (e.g. writing to a file) if you need it to
  survive reboots.
- For safety, consider adding limit switches and wiring them as GPIO
  inputs that halt `move_steps()` if triggered — not included here to
  keep the base scaffold simple.

## License

MIT — free to use and modify for your own build.
