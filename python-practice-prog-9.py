import os


def dir_tree(path):
    dir_contents = os.listdir(path)
    for p in dir_contents:
        if os.path.isdir(p):
            dir_tree(p)
        else:
            print(p)


if __name__ == "__main__":
    dir_tree("C:\\Users\\vyshn\\OneDrive\\Desktop\\Python")