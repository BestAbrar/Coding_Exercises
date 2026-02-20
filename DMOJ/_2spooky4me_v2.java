import java.util.Scanner;
public class _2spooky4me_v2 {
	public static Node head = null;
	public static void insert (int cor, int val, Node pointer){
		Node node = new Node(cor,val,null,null);
		if (head==null) {
			head = node;
			return;
		}
		if (pointer.getCor() == cor) {
		    pointer.setVal(pointer.getVal() + val);
		    return;
		}
		if (pointer.getCor()>cor && pointer.getLeft()==null)
			pointer.setLeft(node);
		else if(pointer.getCor()<cor && pointer.getRight()==null)
			pointer.setRight(node);
		else if(pointer.getCor()>cor && pointer.getLeft()!=null)
			insert(cor,val,pointer.getLeft());
		else if(pointer.getCor()<cor && pointer.getRight()!=null)
			insert(cor,val,pointer.getRight());
		return;
	}
	public static int running=0;
	public static void setVals(Node p) {
		if (p.getLeft()!=null)
			setVals(p.getLeft());
		running+=p.getVal();
		p.setVal(running);
		if(p.getRight()!=null)
			setVals(p.getRight());
		return;
	}
	public static int upper(Node p) {
		while (p.getRight()!=null) {
			p = p.getRight();
		}
		return p.getCor();
	}
	public static int lower(Node p) {
		while (p.getLeft()!=null) {
			p = p.getLeft();
		}
		return p.getCor();
	}
	public static Node prev = null;
	public static int S,L,candy;
	public static void printRanges(Node p) {
	    if (p == null) return;
	    printRanges(p.getLeft());
	    if (prev != null) {
	        int start = prev.getCor();
	        int end = p.getCor() - 1;
	        int value = prev.getVal();
	        if (value<S) {
	        	candy+=p.getCor()-prev.getCor();
	        }
	    }
	    prev = p;
	    printRanges(p.getRight());
	}
	public static void main (String args[]) {
		Scanner sc = new Scanner(System.in);
		int N = sc.nextInt();
		L = sc.nextInt();
		S = sc.nextInt();
		
		for (int i =1; i<=N;i++) {
			int a = sc.nextInt();
			int b = sc.nextInt();
			int s = sc.nextInt();
			insert(a,s,head);
			insert(b+1,-s,head);
		}
		setVals(head);
		candy = L-upper(head)+lower(head);
		printRanges(head);
		System.out.println(candy);
	}
}
class Node{
	Node left = null;
	Node right = null;
	int cor = -1;
	int val = -1;
	public Node(int c, int v, Node l, Node r) {
		cor = c;
		val = v;
		left = l;
		right = r;
	}
	public void setLeft(Node l) {
		left = l;
	}
	public void setRight(Node r) {
		right = r;
	}
	public void setVal(int v) {
		val = v;
	}
	public int getCor() {
		return cor;
	}
	public int getVal() {
		return val;
	}
	public Node getLeft() {
		return left;
	}
	public Node getRight() {
		return right;
	}
}
