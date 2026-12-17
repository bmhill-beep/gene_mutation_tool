def validate_dna(dna_sequence):
    valid_bases = {"A", "T", "G", "C"}

    for base in dna_sequence:
        if base not in valid_bases:
            return False

    return True



def calculate_gc_content(dna_sequence):
    if len(dna_sequence) == 0:
        raise ValueError("DNA sequence cannot be empty")

    gc_count = dna_sequence.count("G") + dna_sequence.count("C")
    gc_percentage = (gc_count / len(dna_sequence)) * 100
    return gc_percentage

def count_bases(dna_sequence):
    counts = {
        "A": dna_sequence.count("A"),
        "T": dna_sequence.count("T"),
        "G": dna_sequence.count("G"),
        "C": dna_sequence.count("C")
    }

    return counts

def get_complement(dna_sequence):
    complement = {
        "A": "T",
        "T": "A",
        "G": "C",
        "C": "G"
    }

    complementary_sequence = ""

    for base in dna_sequence:
        complementary_sequence += complement[base]

    return complementary_sequence

def calculate_base_percentages(dna_sequence):
    percentages = {}

    for base in ["A", "T", "G", "C"]:
        count = dna_sequence.count(base)
        percentage = (count / len(dna_sequence)) * 100
        percentages[base] = percentage

    return percentages

def get_reverse_complement(dna_sequence):
    complementary_sequence = get_complement(dna_sequence)
    reverse_complement = complementary_sequence[::-1]

    return reverse_complement

def main():
    dna_sequence = input("Enter a DNA sequence: ").strip().upper()
    print("Gene Mutation Tool")
    print("DNA sequence:", dna_sequence)
    print("Sequence length:", len(dna_sequence))
    if not validate_dna(dna_sequence):
        print("Invalid DNA sequence")
        return

    print("DNA sequence is valid")
    base_counts = count_bases(dna_sequence)

    print("Base counts:")
    for base, count in base_counts.items():
        print(base, ":", count)

    complementary_sequence = get_complement(dna_sequence)

    print("Complementary DNA:", complementary_sequence)

    base_percentages = calculate_base_percentages(dna_sequence)

    print("Base percentages:")
    for base, percentage in base_percentages.items():
        print(base, ":", round(percentage, 2), "%")

    reverse_complement = get_reverse_complement(dna_sequence)

    print("Reverse Complement:", reverse_complement)

    try:
        gc_content = calculate_gc_content(dna_sequence)
        print("GC content:", gc_content, "%")
        if gc_content >= 50:
            print("GC content is relatively high")
        else:
            print("GC content is relatively low")
    except ValueError as error:
        print("Error:", error)
    print("Analysis completed successfully!")


if __name__ == "__main__":
    main()
