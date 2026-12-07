import re  # Parse the laboratory slot labels without adding a third-party date library.


SLOT_PATTERN = re.compile(r"^([A-Za-z]+)\s+(\d{1,2}):(\d{2})-(\d{1,2}):(\d{2})$")  # Day plus a start and end clock time.


def parse_slot(label):  # Turn one slot label into a day and minute range.
    match = SLOT_PATTERN.match(label.strip())  # Accept the labels produced by the fake calendar.
    if match is None:  # An unknown label cannot be compared as a clock interval.
        return None  # Let the caller keep the older text check for that label.
    day = match.group(1).lower()  # Treat Monday and monday as the same day.
    start = int(match.group(2)) * 60 + int(match.group(3))  # Convert the start clock time to minutes.
    end = int(match.group(4)) * 60 + int(match.group(5))  # Convert the end clock time to minutes.
    return day, start, end  # Return the comparable interval.


def find_schedule_conflicts(labels):  # Find pairs whose clock times overlap on the same day.
    parsed = []  # Keep only labels that contain a real interval.
    for label in labels:  # Inspect every selected study slot.
        slot = parse_slot(label)  # Try to read the day and the clock range.
        if slot is not None:  # Skip labels that are not time ranges.
            parsed.append((label, slot))  # Remember the original text with its interval.
    conflicts = []  # Collect human-readable overlap descriptions.
    for left_index, (left_label, left_slot) in enumerate(parsed):  # Compare each slot with the later ones.
        left_day, left_start, left_end = left_slot  # Unpack the first interval.
        for right_label, right_slot in parsed[left_index + 1:]:  # Avoid comparing a pair twice.
            right_day, right_start, right_end = right_slot  # Unpack the second interval.
            same_day = left_day == right_day  # Overlap matters only on one calendar day.
            clocks_overlap = left_start < right_end and right_start < left_end  # Touching endpoints do not overlap.
            if same_day and clocks_overlap:  # Record a real scheduling conflict.
                conflicts.append(f"{left_label} overlaps {right_label}")  # Keep both labels for the database trace.
    return conflicts  # Return every conflicting pair.
