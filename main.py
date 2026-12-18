from pathlib import Path

# Midnight Pantry contingency, sweet cluster instead of noodles:
# a 90-second mug brownie from shelf staples, exact ratios,
# microwave timing branches, and a doneness lock so it never
# turns into rubber. Judge sees usefulness, clarity, flavour.
TEXT = (
    "90-Second Pantry Mug Brownie. Serves 1, no oven, one mug. "
    "In a 350ml mug whisk 3 tbsp flour, 2 tbsp cocoa, 2 tbsp sugar, "
    "pinch of salt (ratio 3:2:2). Stir in 2 tbsp milk or water and "
    "1 tbsp neutral oil until no dry pockets remain; fold in 1 tbsp "
    "chocolate chips or chopped chocolate if you have it. Microwave "
    "at 800W for 60 seconds, then in 10-second bursts: done when the "
    "top looks set but the centre still wobbles like jelly and a "
    "spoon leaves a glossy trail, usually 70-90 seconds total. "
    "Rest 2 minutes; it finishes cooking and turns fudgy, not cakey. "
    "Rubbery means 20 seconds too long: note your wattage for next time. "
    "No cocoa? Swap in 1 tbsp instant coffee plus 1 extra tbsp sugar "
    "for a mocha version. Too bitter: dust with icing sugar or add "
    "a spoon of jam on top. Pro tip: a pinch of flaky salt and 1/4 "
    "tsp vanilla or cinnamon makes boxed-mix flavour taste bakery-made, "
    "and eating it warm from the mug saves every dish you own."
)


def main() -> None:
    if not 600 <= len(TEXT) <= 950:
        raise ValueError(f"card must be 600-950 chars, got {len(TEXT)}")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
