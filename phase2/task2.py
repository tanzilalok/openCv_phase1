import cv2

# ---------------------------------------------------------------
# EXAMPLE RUN (what you type and what the program prints)
# ---------------------------------------------------------------
# Enter the image path: <you type your own image path here>
# Height: 450
# Width: 589
# Channels: 3
# What do you want to draw? (line / circle / rectangle / text): line
# Enter x1: 50
# Enter y1: 50
# Enter x2: 300
# Enter y2: 50
# (a window opens and shows the image with the line, press any key to close)
# Do you want to save the image? (yes / no): yes
# Enter output file name (example: output.jpg): line_output.jpg
# Image saved as line_output.jpg
# ---------------------------------------------------------------

# Ask the user for the image location
path = input("Enter the image path: ")
# You type: your own image path, for example C:\Users\User\Pictures\photo.jpg
# (no quote marks)

# Load the image
image = cv2.imread(path)

if image is None:
    # If the path is wrong, you will see:
    # Could not load the image. Check the path.
    print("Could not load the image. Check the path.")
else:
    # Image information
    height, width, channels = image.shape
    print("Height:", height)      # Output example: Height: 450
    print("Width:", width)        # Output example: Width: 589
    print("Channels:", channels)  # Output example: Channels: 3

    # Ask what to draw
    choice = input("What do you want to draw? (line / circle / rectangle / text): ")
    # You type one of these in lowercase: line, circle, rectangle, text

    if choice == "line":
        # You type, for example:
        # Enter x1: 50
        # Enter y1: 50
        # Enter x2: 300
        # Enter y2: 50
        x1 = int(input("Enter x1: "))
        y1 = int(input("Enter y1: "))
        x2 = int(input("Enter x2: "))
        y2 = int(input("Enter y2: "))
        cv2.line(image, (x1, y1), (x2, y2), (0, 255, 0), 2)

    elif choice == "circle":
        # You type, for example:
        # Enter center x: 200
        # Enter center y: 200
        # Enter radius: 60
        x = int(input("Enter center x: "))
        y = int(input("Enter center y: "))
        radius = int(input("Enter radius: "))
        cv2.circle(image, (x, y), radius, (0, 0, 255), 2)

    elif choice == "rectangle":
        # You type, for example:
        # Enter x1 (top-left): 50
        # Enter y1 (top-left): 50
        # Enter x2 (bottom-right): 250
        # Enter y2 (bottom-right): 200
        x1 = int(input("Enter x1 (top-left): "))
        y1 = int(input("Enter y1 (top-left): "))
        x2 = int(input("Enter x2 (bottom-right): "))
        y2 = int(input("Enter y2 (bottom-right): "))
        cv2.rectangle(image, (x1, y1), (x2, y2), (255, 0, 0), 2)

    elif choice == "text":
        # You type, for example:
        # Enter the text: Hello OpenCV
        # Enter x: 50
        # Enter y: 100
        text = input("Enter the text: ")
        x = int(input("Enter x: "))
        y = int(input("Enter y: "))
        cv2.putText(image, text, (x, y), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (255, 255, 255), 2)

    else:
        # If you type something else, you will see:
        # Please type line, circle, rectangle or text.
        print("Please type line, circle, rectangle or text.")

    # Show the result (only if the user chose a valid option)
    if choice in ("line", "circle", "rectangle", "text"):
        # A window named "Result" opens with your drawing.
        # Press any key to close it.
        cv2.imshow("Result", image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()

        # Ask to save
        save = input("Do you want to save the image? (yes / no): ")
        # You type: yes   (or no)

        if save == "yes":
            output_name = input("Enter output file name (example: output.jpg): ")
            # You type, for example: line_output.jpg
            # (always include .jpg or .png at the end)
            cv2.imwrite(output_name, image)
            print("Image saved as", output_name)
            # Output example: Image saved as line_output.jpg
        else:
            # If you type no, you will see:
            # Image not saved.
            print("Image not saved.")