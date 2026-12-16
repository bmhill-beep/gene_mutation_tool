def validate_dna(dna_sequence):
    valid_bases = {"A", "T", "G", "C"}

    for base in dna_sequence:
        if base not in valid_bases:
            return False

    return True


def calculate_gc_content(dna_sequence):
    gc_count = dna_sequence.count("G") + dna_sequence.count("C")
    gc_percentage = (gc_count / len(dna_sequence)) * 100
    return gc_percentage

def main():
    dna_sequence = "ATGCGTACGTAG"
    print("Gene Mutation Tool")
    print("DNA sequence:", dna_sequence)
    print("Sequence length:", len(dna_sequence))
    if validate_dna(dna_sequence):
        print("DNA sequence is valid")
    else:
        print("Invalid DNA sequence")
    gc_content = calculate_gc_content(dna_sequence)
    print("GC content:", gc_content, "%")


if __name__ == "__main__":
    main()
