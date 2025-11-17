import Pyro5.api


def main():
    
    try:
       
        uri = "PYRO:CatFileService@localhost:9090"

        print("Connecting to CatFileService...")
        file_service = Pyro5.api.Proxy(uri)

        print("Connected to CatFileService")
        print("=" * 50)

       
        filename = input("Enter the filename to read: ")

       
        opened = file_service.openFile(filename)
        if opened:
            print("File opened successfully!")
            print("=" * 50)
            print("File Contents:")
            print("=" * 50)

           
            line_number = 1

            while True:
                line = file_service.nextLine()

               
                if line is None:
                    break

                print(f"{line_number}: {line}")
                line_number += 1

            print("=" * 50)
            print("End of file reached.")

            
            closed = file_service.closeFile()
            if closed:
                print("File closed successfully!")
            else:
                print("Error closing file!")
        else:
            print(f"Failed to open file: {filename}")
            print("Make sure the file exists and is accessible by the server.")

    except Exception as e:
        print(f"Client exception: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
