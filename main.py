# Courier delivery order program

# Function to get valid number of packages
def get_package_count():
    while True:
        try:
            count = int(input("How many packages to deliver? (max 5): "))

            if 1 <= count <= 5:
                return count
            else:
                print("Please enter a number between 1 and 5.")

        except ValueError:
            print("Invalid input! Enter a number.")


# Function to get valid distance
def get_distance(package_number):
    while True:
        try:
            distance = float(
                input(f"Enter distance for package {package_number} (km): ")
            )

            if distance > 0:
                return distance
            else:
                print("Distance must be greater than 0.")

        except ValueError:
            print("Invalid input! Enter a number.")


# Main program
packages = []

count = get_package_count()

# collect package distances
for i in range(count):
    distance = get_distance(i + 1)
    packages.append(distance)

# sort from closest to farthest
packages.sort()

# display delivery order
print("\nDelivery order:")

for i, distance in enumerate(packages, start=1):
    print(f"{i}. {distance}km")
