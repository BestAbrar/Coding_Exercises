import java.util.Scanner;

public class Triple_Fat_Ladies {
	public static void main (String args[]) {
		Scanner sc = new Scanner(System.in);
		int n = sc.nextInt();
		for (int i =1; i<=n;i++) {
			int input = sc.nextInt();
			while(Math.pow(input,3)%1000!=888) {
				input++;
			}
			System.out.println(input);
		}
	}
}
