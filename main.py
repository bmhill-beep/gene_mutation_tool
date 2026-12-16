
def calculate_gc_content(dna_sequence):
    gc_count = dna_sequence.count("G") + dna_sequence.count("C")
    gc_percentage = (gc_count / len(dna_sequence)) * 100
    return gc_percentage

def main():
    dna_sequence = "ATGCGTACGTAG"

    print("Gene Mutation Tool")
    print("DNA sequence:", dna_sequence)
    print("Sequence length:", len(dna_sequence))

    gc_content = calculate_gc_content(dna_sequence)
    print("GC content:", gc_content, "%")


if __name__ == "__main__":
    main()
