def get_dtmf_input():
    while True:
        dtmf = input("Press 1 or 2: ").strip()
        if dtmf in ['1', '2']:
            return dtmf
        print("Invalid input. Please press 1 or 2.")
