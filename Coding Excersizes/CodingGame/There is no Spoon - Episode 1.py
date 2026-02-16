grid1=[['0', '0'], ['0', '.']]
grid2=[['0', '.', '0', '.', '0']]
grid3=[['0'], ['0'], ['0'], ['0']]
grid4=[['0', '.', '0'], ['.', '.', '.'], ['0', '.', '0']]
grid5=[['0', '0', '0'], ['.', '0', '.'], ['.', '0', '.']]
grid6=[['0', '.', '.', '.'], ['.', '0', '.', '.'], ['.', '.', '0', '.'], ['.', '.', '.', '0']]
grid7=[['0', '0', '.', '0'], ['0', '.', '0', '0'], ['.', '0', '.', '0'], ['0', '0', '0', '.']]
grid8=[['.', '.', '0', '.', '.', '.', '.'], ['.', '.', '.', '.', '.', '.', '.'], ['.', '.', '0', '.', '0', '.', '0'], ['.', '.', '.', '.', '.', '.', '.'], ['0', '.', '0', '.', '0', '.', '.'], ['.', '.', '.', '.', '.', '.', '.'], ['.', '.', '.', '.', '0', '.', '.']]

grids = [grid1, grid2, grid3, grid4, grid5, grid6, grid7, grid8]

grid = grids[2]
width = len(grid[0])
height = len(grid)

def test ():
    for i in range(height):
        for j in range(width):
            if grid[i][j]=='0':
                output = ""
                output += str(j) +" "+str(i)+" "
                x = "".join(grid[i][j+1:width]).find('0')
                if x!=-1:
                    output += str(j+x+1) +" "+str(i) +" "
                else:
                    output += "-1 -1 "
                y=1
                while i+y < height and grid[i+y][j]!='0':
                    y+=1
                if i+y < height and grid[i+y][j]=='0':
                    output += str(j) +" "+str(i+y)
                else:
                    output += "-1 -1"
                print(output)
test()