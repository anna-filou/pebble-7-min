# shoot.py PLATFORM OUT-FOLDER step...: presses buttons in the emulator and saves pictures of the
# screen in Pebble's bright colors. A step is up, down, select, back, or NAME.png for a picture.
import json, os, socket, subprocess, sys, time

plat, out = sys.argv[1:3]
port = json.load(open('/tmp/pb-emulator.json'))[plat]['4.44']['qemu']['monitor']
KEYS = dict(back='left', up='up', select='right', down='down')
s = socket.create_connection(('127.0.0.1', port))
s.settimeout(5)

def wait():
    b = b''
    while not b.endswith(b'(qemu) '):
        b += s.recv(4096)

wait()
for step in sys.argv[3:]:
    if step.endswith('.png'):
        time.sleep(.6)
        subprocess.run(['pebble', 'screenshot', '--emulator', plat, '--vnc', '--no-open',
                        '--no-correction', os.path.join(out, step)],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=30)
    else:
        s.sendall(b'sendkey ' + KEYS[step].encode() + b' 60\n')
        wait()
        time.sleep(.7 if step in ('select', 'back') else .4)
