import java.util.Scanner;

public class _2spooky4me {
	
	public static int diff[]=null;
	public static int findcandy (int arr[][]) {
		return -1;
	}
	public static int[][] insert (int arr[][], int cor, int val){
		int temp[][] = new int[arr.length+1][2];
		if (arr.length<=1) {
			if (arr.length==1) {
				temp[0][0]=cor;
				temp[0][1]=val;
				return temp;
			}
			else {
				if (arr[0][0]<cor) {
					temp[0][0]=cor;
					temp[0][1]=val;
					temp[1]=arr[0];
				}
				else {
					temp[1][0]=cor;
					temp[1][1]=val;
				}
				return temp;
			}
		}
		for (int i =0;i<arr.length;i++) {
			temp[i]=arr[i];
		}
		int left = 0;
		int right  = arr.length-1;
		int index = right/2;
		while(left<=right&&arr[index][0]!=cor) {
			left=(arr[index][0]<cor)?left:index-1;
			right=(arr[index][0]>cor)?right:index+1;
			index=(left+right)/2;
		}
		if (arr.length==0 || arr[index][0]!=cor) {
			index = (arr[index][0]<cor)?index+1:index;
			temp[index][0]=cor;
			temp[index][1]=val;
			for (int i = index;i<arr.length;i++) {
				temp[i+1]=arr[i];
			}
		}
		return temp;
	}
	public static void main (String args[]) {
		Scanner sc = new Scanner(System.in);
		int N = sc.nextInt();
		int L = sc.nextInt();
		int S = sc.nextInt();
		int coords[][]= new int[0][2];
		
		for (int i =1; i<=N;i++) {
			int a = sc.nextInt();
			int b = sc.nextInt();
			int s = sc.nextInt();
			coords = insert(coords,a,s);
			coords = insert(coords,b,-s);
		}
		for (int i = 0;i<coords.length;i++) {
			for (int j = 0; j<coords[0].length;j++) {
				System.out.print(coords[i][j]+",");
			}
			System.out.println();
		}
	}
}
