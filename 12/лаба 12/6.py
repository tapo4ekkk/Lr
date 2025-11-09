with open('123.txt') as f:
    lines = f.readlines()
    non_empty_lines = (line for line in lines if not line.isspace())
    with open('temporary.txt', 'w') as n_f:
        n_f.writelines(non_empty_lines)