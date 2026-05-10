# Dimensions of each image in the format (width, height)
image_dimensions = [(640, 480), (800, 600), (1024, 768), (1280, 720), (1920, 1080)]

print(image_dimensions[1][0]) # take 2nd tuple in the list and then take the 1st element of that tuple



image_filenames = ['img_001.jpg', 'img_002.jpg', 'img_003.jpg', 'img_004.jpg', 'img_005.jpg', 'img_006.jpg', 'img_007.jpg']

# TODO Modify this code so it prints the filenames of the last three images
last_three_filenames = image_filenames[-3:]
print(last_three_filenames)