import java.awt.*;
import java.awt.event.*;

public class LoginFormAWT extends Frame implements ActionListener {
    Label userLabel, passLabel, messageLabel;
    TextField userText, passText;
    Button loginButton;

    public LoginFormAWT() {
        // Set layout and title
        setLayout(new FlowLayout());
        setTitle("Login Form");

        // Username Label and Text Field
        userLabel = new Label("Username:");
        userText = new TextField(20);

        // Password Label and Password Field
        passLabel = new Label("Password:");
        passText = new TextField(20);
        passText.setEchoChar('*');

        // Login Button
        loginButton = new Button("Login");
        loginButton.addActionListener(this);

        // Message Label for feedback
        messageLabel = new Label();

        // Adding components to frame
        add(userLabel);
        add(userText);
        add(passLabel);
        add(passText);
        add(loginButton);
        add(messageLabel);

        // Frame settings
        setSize(300, 150);
        setVisible(true);

        // Window close event
        addWindowListener(new WindowAdapter() {
            public void windowClosing(WindowEvent we) {
                System.exit(0);
            }
        });
    }

    public void actionPerformed(ActionEvent e) {
        String username = userText.getText();
        String password = passText.getText();

        if (username.equals("admin") && password.equals("admin")) {
            messageLabel.setText("Login Successful!");
        } else {
            messageLabel.setText("Invalid Credentials");
        }
    }

    public static void main(String[] args) {
        new LoginFormAWT();
    }
}