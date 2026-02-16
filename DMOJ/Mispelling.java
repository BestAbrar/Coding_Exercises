import java.util.Scanner;

public class Mispelling {
	public static void main (String args[]) {
		Scanner sc = new Scanner(System.in);
		int n = sc.nextInt();
		for (int i =1; i<=n;i++) {
			int index = sc.nextInt();
			String str = sc.nextLine();
			System.out.println(i+str.substring(0,index)+str.substring(index+1));
		}
	}
}
