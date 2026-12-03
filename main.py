import os

TEXT = """Seven-Day Desk-Break Plan: one 3-4 min break a day, no equipment, at your desk. Sit tall, feet flat; move gently, stop if it hurts. Seated unless it says stand.
Mon 9:30 Unfold (4 min): shoulder rolls 10x each way, neck turns 5x each side, 4 slow breaths (in 4s, out 4s).
Tue 11:00 Eye rescue (3 min): gaze 20 ft away 20s, blink 10x, palms over eyes 20s, chin tucks 8x (hold 3s).
Wed 13:30 Midweek creak (4 min): seated twist 20s each side, arm across chest 20s each, march in place 30s.
Thu 15:00 Slump buster (4 min): squeeze shoulder blades 10x (hold 5s), hands behind back, lift 20s, 4 slow breaths.
Fri 10:00 Unkink (4 min): wrist circles 10x, finger spreads 10x, hamstring stretch 20s each leg, eye rest 20s.
Sat 11:00 Recovery (4 min): neck half-circles 5x each way, shoulder shrugs 10x, stand, reach up 20s, 4 slow breaths.
Sun 18:00 Ready again (4 min): shoulder rolls 10x, seated twist 20s each side, gaze far away 20s, 4 slow breaths. Monday again - less creaky."""

def main():
    # Gate: entry must be 1-1000 chars, so validate before writing anything.
    text = TEXT.strip()
    if not text:
        raise ValueError("entry text is empty")
    if len(text) > 1000:
        raise ValueError(f"entry text is {len(text)} chars, over the 1000-char limit")
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")

if __name__ == "__main__":
    main()
