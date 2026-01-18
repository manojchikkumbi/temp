import sys

def main():
    if len(sys.argv) != 2:
        print("Usage: python app.py <temperature_in_celsius>")
        sys.exit(1)

    celsius = float(sys.argv[1])
    fahrenheit = (celsius * 9 / 5) + 32

    print(f"Temperature in Fahrenheit: {fahrenheit}")

if __name__ == "__main__":
    main()
