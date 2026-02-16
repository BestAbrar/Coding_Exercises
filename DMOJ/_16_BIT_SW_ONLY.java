import java.util.Scanner;

public class _16_BIT_SW_ONLY {

	public static void main (String args[]) {
		Scanner sc = new Scanner(System.in);
		int n = sc.nextInt();
		for (int i =0; i<n;i++) {
			long a = sc.nextLong();
			long b = sc.nextLong();
			long p = sc.nextLong();
			if (a*b==p) {
				System.out.println("POSSIBLE DOUBLE SIGMA");
			}
			else {
				System.out.println("16 BIT S/W ONLY");
			}
		}
	}

}
