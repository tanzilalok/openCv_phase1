import cv2

# Ask the user for the image location
path = input("Enter the image path: ")

# Load the image
image = cv2.imread(path)

if image is None:
    print("Could not load the image. Check the path.")
else:
    # Image information
    height, width, channels = image.shape
    print("Height:", height)
    print("Width:", width)
    print("Channels:", channels)

    # Convert to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Ask the user: show or save
    choice = input("Do you want to show or save? ")

    if choice == "show":
        cv2.imshow("Gray Image", gray)
        cv2.waitKey(0)
        cv2.destroyAllWindows()

    elif choice == "save":
        output_name = input("Enter output file name (example: output.jpg): ")
        cv2.imwrite(output_name, gray)
        print("Image saved as", output_name)

    else:
        print("Please type show or save.")