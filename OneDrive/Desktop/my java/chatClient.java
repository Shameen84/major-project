import java.io.*;
import java.net.*;

public class ChatClient {
    public static void main(String[] args) {
        try {
            // Connect to the server on localhost and port 12345
            Socket socket = new Socket("localhost", 12345);
            System.out.println("Connected to the server!");
            
            // Input and Output streams to read and write data to/from the server
            BufferedReader input = new BufferedReader(new InputStreamReader(socket.getInputStream()));
            PrintWriter output = new PrintWriter(socket.getOutputStream(), true);

            // Read and send messages in a loop
            BufferedReader userInput = new BufferedReader(new InputStreamReader(System.in));
            String message;
            
            while (true) {
                // Send message to server
                System.out.print("Client: ");
                message = userInput.readLine();
                output.println(message);

                // Read server message
                String serverMessage = input.readLine();
                System.out.println("Server: " + serverMessage);
            }
        } catch (IOException e) {
            e.printStackTrace();
        }
    }
}
