import java.io.*;
import java.net.*;

public class ChatServer { 
 public static void main(String[] args) {
        try {
            // Create server socket and bind to port 12345
            ServerSocket serverSocket = new ServerSocket(12345);
            System.out.println("Server is waiting for client connection...");
            
            // Accept the client connection
            Socket clientSocket = serverSocket.accept();
            System.out.println("Client connected!");

            // Input and Output streams to read and write data to/from the client
            BufferedReader input = new BufferedReader(new InputStreamReader(clientSocket.getInputStream()));
            PrintWriter output = new PrintWriter(clientSocket.getOutputStream(), true);
            
            // Read and send messages in a loop
            String message;
            BufferedReader userInput = new BufferedReader(new InputStreamReader(System.in));

            while (true) {
                // Read client message
                message = input.readLine();
                if (message != null) {
                    System.out.println("Client: " + message);
                }
                
                // Send server message
                System.out.print("Server: ");
                String serverMessage = userInput.readLine();
                output.println(serverMessage);
            }

          } catch (IOException e) {
            e.printStackTrace();
        }
    }
}
