import java.util.ArrayList;

public class Equations {
    
    private ArrayList<String> numbers;
    private String userInput;

    public Equations() {
        numbers = new ArrayList<>();
    }

    public ArrayList<String> getNumbers() {
        return numbers;
    }

    public void setNumbers(String number) {
        numbers.add(number);
    }

    public String getUserInput() {
        return userInput;
    }

    public void setUserInput(String userInput) {
        this.userInput = userInput;
    }
    
    public double getSquareRoot(int number) {
        return Math.sqrt(number);
    }

    public double getSquare(int number) {
        return ((double) number * number);
    }

    public void solve(String userInput) {
        setNumbers(userInput.split("[/\\s]+").toString());
        char[] characterArray = getNumbers().toString().toCharArray();
        int s = 0;
        for (char c : characterArray) {
            if (c == '+') {
                if (Character.isDigit(c + 2)) { // +2 because accounting for spaces.
                    s = (c + (c - 1));
                    if ((c + 2) == '=') {
                        if (Character.isDigit(c + 2)) {
                            s = (s - (c - 2)); 
                        }
                    }  
                }
            }
            else if (c == '-') {
                if (Character.isDigit(c + 2)) {
                    s = (c - (c - 1));
                    if ((c + 2) == '=') {
                        if (Character.isDigit((int) c + 2)) {
                            s = (s + (c - 2)); 
                        }
                    }  
                }
            }
        }
        System.out.println("x = " + (s / ((int) c - 3)));
    }

    public static void main(String[] args) {
        Equations e = new Equations();
        e.solve("2x + 2 = 4");
    }

}