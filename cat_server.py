import Pyro5.api
import Pyro5.server


@Pyro5.api.expose
class CatServer:
   

    def __init__(self):
       
        self.file_handle = None
        self.current_file = None

    def openFile(self, filename):
       
        try:
            
            if self.file_handle is not None:
                self.closeFile()

           
            self.file_handle = open(filename, 'r')
            self.current_file = filename
            print(f"Server: File '{filename}' opened successfully.")
            return True

        except FileNotFoundError:
            print(f"Server: Error - File '{filename}' not found.")
            self.file_handle = None
            self.current_file = None
            return False

        except Exception as e:
            print(f"Server: Error opening file '{filename}': {str(e)}")
            self.file_handle = None
            self.current_file = None
            return False

    def nextLine(self):
        
        if self.file_handle is None:
            print("Server: No file is currently open.")
            return None

        try:
            line = self.file_handle.readline()
           
            if line == '':
                print("Server: End of file reached.")
                return None

            
            return line.rstrip('\n')

        except Exception as e:
            print(f"Server: Error reading from file: {str(e)}")
            return None

    def closeFile(self):
 
        if self.file_handle is None:
            print("Server: No file is currently open.")
            return False

        try:
            self.file_handle.close()
            print(f"Server: File '{self.current_file}' closed successfully.")
            self.file_handle = None
            self.current_file = None
            return True

        except Exception as e:
            print(f"Server: Error closing file: {str(e)}")
            return False


def main():
   
    daemon = Pyro5.server.Daemon(host="localhost", port=9090)

   
    cat_server = CatServer()

   
    uri = daemon.register(cat_server, "CatFileService")

    print("CatServer is running and ready to accept requests...")
    print(f"Server URI: {uri}")
    print("Server bound to localhost:9090")
    print("Service name: CatFileService")
    print("-" * 50)

    
    daemon.requestLoop()


if __name__ == "__main__":
    main()
