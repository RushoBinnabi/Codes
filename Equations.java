/**
 * Name: Rusho Binnabi
 * Date: 12/20/2026
 * Project: Equations.java
 * Contact Information: RushoBinnabi123@yahoo.com
 */

import java.util.ArrayList;

public class Equations {

    // this Equations class helps solve equations, like a modern calculator.
    
    private ArrayList<String> numbers;
    private String userInput;

    /**
     * this Equations() constructor initializes the objects and variables.
     */

    public Equations() {
        numbers = new ArrayList<>();
    }

    /**
     * this getNumbers() method gets the list of numbers.
     * @return the list of numbers.
     */

    public ArrayList<String> getNumbers() {
        return numbers;
    }

    /**
     * this setNumbers() method sets the list of numbers.
     * @param number the numbers being set into the list of numbers.
     */

    public void setNumbers(String number) {
        numbers.add(number);
    }

    /**
     * this getUserInput() method gets the user input.
     * @return the user input.
     */

    public String getUserInput() {
        return userInput;
    }

    /**
     * this setUserInput() method sets the user input.
     * @param userInput the user input being set.
     */

    public void setUserInput(String userInput) {
        this.userInput = userInput;
    }

    /**
     * this getSquareRoot() method gets the square root of a number.
     * @param number the number that will be square rooted.
     * @return the square root of a number.
     */
    
    public double getSquareRoot(int number) {
        return Math.sqrt(number);
    }

    /**
     * this getSquare() method  gets the squared value of a number.
     * @param number the number being squared.
     * @return the squared value of a number.
     */

    public double getSquare(int number) {
        return ((double) number * number);
    }

    /**
     * this solve() method solves the user inputted equations.
     * @param userInput the user input (the equations) being solved.
     */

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

    /**
     * this main() method runs the code.
     * @param args the code being run.
     */

    public static void main(String[] args) {
        Equations e = new Equations();
        e.solve("2x + 2 = 4");
    }

}