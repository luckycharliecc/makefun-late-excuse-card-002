import os

def get_line():
    # One bank detail only: the shop sells just 3 black-gold
    # lifetime cards ever, numbered 001-003, so 002 must be perfect.
    return "Sorry I'm late: card 002, one of only 3 black-gold lifetime cards we'll ever sell, kept printing crooked — and I don't ship crooked."

def main():
    o = os.getenv('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(o, exist_ok=True)
    with open(o + '/entry.txt', 'w') as fh:
        fh.write(get_line())

if __name__ == '__main__':
    main()
