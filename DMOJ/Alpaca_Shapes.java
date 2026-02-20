import java.util.Scanner;

public class Alpaca_Shapes {

	public static void main(String[] args) {
		Scanner sc = new Scanner(System.in);
		int S = sc.nextInt();
		int R = sc.nextInt();
		String bigger = (Math.pow(S,2)>Math.PI*Math.pow(R,2))?"SQUARE":"CIRCLE";
		System.out.println(bigger);
	}

}
