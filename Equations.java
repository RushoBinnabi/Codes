public class Equations {
    
    private String[] numbers;
    private String userInput;

    public Equations() {
        
    }

    public String[] getNumbers() {
        return numbers;
    }

    public void setNumbers(String[] numbers) {
        this.numbers = numbers;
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

    public static void main(String[] args) {
        // to-do.
    }

}