def write_integers_to_file(filename="integers"):
    try:
        with open (filename, 'w') as f:
            for i in range(101):
                f.write(f"{i}\n")
            print(f"Tiedosto '{filename}' luotu onnistuneesti.")
    except IOError as e:
        print(f"Virhe tiedostoon kirjoitettaessa: {e}")
        raise

def read_and_print_integers(filename="integers.txt", count=50):
    numbers = []
    try:
        with open(filename, 'r') as f:
            for i in range(count):
                line = f.readline()
                if not line:
                    break
                try:
                    number = int(line.strip())
                    numbers.append(number)
                except ValueError:
                    print(f"Virheellinen rivi {i+1}: '{line.strip()}'")
                    raise ValueError(f"Tiedosto sisältää virheellistä dataa.")
    except FileNotFoundError:
            print(f"Virhe: Tiedostoa '{filename}' ei löytynyt.")
            raise
    except IOError as e:
            print(f"Virhe tiedostoa lukiessa: {e}")
            raise

   
    if numbers:
        print(f"Luettiin {len(numbers)} ensimmäistä lukua:")
        print(numbers)
    else:
        print("Ei luettu lukuja.")

    return numbers