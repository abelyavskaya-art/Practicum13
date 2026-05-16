for hod in range(100, 334):
    mat = hod * 3

    # Convert numbers to string.
    hod_str =str(hod)
    mat_str = str(mat)

    letters = hod_str + mat_str

    # Check all 6 numbers.
    if len(set(letters)) == 6:
        print(f"{hod}+{hod}+{hod}={mat}")
