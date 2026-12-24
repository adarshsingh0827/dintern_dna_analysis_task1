"""DNA Sequence Analysis: validation, length, nucleotide counts and GC content."""

VALID_BASES = "ATGC"


def clean_sequence(sequence):
    """Remove spaces/newlines and convert to uppercase."""
    return "".join(sequence.split()).upper()


def find_invalid_characters(sequence):
    """Return a sorted list of characters that are not A, T, G or C."""
    return sorted(set(sequence) - set(VALID_BASES))


def count_nucleotides(sequence):
    """Return the count of each nucleotide."""
    return {base: sequence.count(base) for base in VALID_BASES}


def gc_content(sequence):
    """Return GC content as a percentage."""
    gc = sequence.count("G") + sequence.count("C")
    return gc / len(sequence) * 100


def analyze(sequence, name="Sequence"):
    """Validate a DNA sequence and print its analysis."""
    sequence = clean_sequence(sequence)
    print(f"\n--- {name} ---")

    if not sequence:
        print("Error: the sequence is empty.")
        return

    print(f"Sequence   : {sequence}")

    invalid = find_invalid_characters(sequence)
    if invalid:
        print(f"Error: invalid characters found: {', '.join(invalid)}")
        return

    print(f"Length     : {len(sequence)} bases")
    for base, count in count_nucleotides(sequence).items():
        print(f"Count of {base} : {count}")
    print(f"GC content : {gc_content(sequence):.2f}%")


def main():
    samples = {
        "Sample 1": "ATGCGTACGTTAG",
        "Sample 2": "ggcgcgatccgg",
        "Sample 3": "ATATTAAGCATAT",
    }
    for name, sequence in samples.items():
        analyze(sequence, name)

    user_sequence = input("\nEnter your own DNA sequence (or press Enter to quit): ")
    if user_sequence.strip():
        analyze(user_sequence, "Your sequence")


if __name__ == "__main__":
    main()
