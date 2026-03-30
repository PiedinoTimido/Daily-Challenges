# noinspection SpellCheckingInspection
def dompier_music(switches):
    notes_map = {  # initialize the note map
        261: "C4",
        294: "D4",
        329: "E4",
        349: "F4",
        392: "G4",
        440: "A4",
        494: "B4",
        523: "C5",
        0: "REST"
    }

    music_notes = [] #inalize the list

    for binary_str in switches:
        decimal_val = int(binary_str, 2) #so basicly add base 2 to the binary string or o don't know
        #I don't know how binary works... so AI helped me here

        #decimal to notes
        if decimal_val in notes_map: #so if decimal is in note map
            note = notes_map[decimal_val] #note = to the decimal val found in notes map
            music_notes.append(note) #and add that in the list!
    return music_notes #return


print(dompier_music(
    ["0100000101", "0000000000", "0100000101", "0100100110", "0000000000", "0100000101", "0000000000", "0101011101",
     "0000000000", "0101001001", "0000000000", "0000000000"]))