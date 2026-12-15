def shortest_seq_barcodes(inputs: list[str]) -> int:
    total = 0
    for barcode in inputs:
        if barcode.count('?') == len(barcode):
            total += 1
            continue

        curr_subseq = ['?']
        i = 0

        while True:
            curr_length = len(curr_subseq)
            valid = True

            for i, color in enumerate(barcode):
                if color == '?':
                    continue

                matching_subseq_color_idx = i % curr_length
                matching_subseq_color = curr_subseq[matching_subseq_color_idx]
                if matching_subseq_color != color:
                    if matching_subseq_color == '?':
                        curr_subseq[matching_subseq_color_idx] = color
                        continue
                    else:
                        # current color doesn't match subseq, increase length
                        curr_subseq = list((curr_length + 1) * '?')
                        valid = False
                        break
            if valid:
                total += len(curr_subseq)
                break
    return total

part_two = True
inputs = ""

with open('day4/part2-input1.txt') as f:
    inputs = [line.strip() for line in f.readlines()] 
    if part_two: inputs = ["".join(inputs)]

print(shortest_seq_barcodes(inputs))