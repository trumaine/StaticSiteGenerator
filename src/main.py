import os
import shutil
from textnode import TextNode, TextType


def copy_contents(source, destination):
    #delete contents of destination (public)
    if os.path.exists(destination):
        for item in os.listdir(destination):
            print(item)
    
    #recursive function to copy all files and subdirectories

    #call re
    


def main():
    copy_contents("./static", "./public")


main()
