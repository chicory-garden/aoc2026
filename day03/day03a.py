def main():
    with open("input.txt") as file:
        trees = file.readlines()

    tree_squares = 0


    for r in range(len(trees)-1):
        row = trees[r]

        tl = row.find("#", 0, len(row)-2)

        while tl != -1:
            #print(tl, r, "#1")
            tr = row.find("#", tl+1)

            
            while tr != -1:

               
                b = r + (tr - tl)
                #print(tr, r, "#2", b)

                
                if b < len(trees):
                    bottom_left = trees[b][tl]
                    bottom_right = trees[b][tr]

                    #print(bottom_left, bottom_right)

                    if bottom_left == "#" and bottom_right == "#":
                        #print("yes")
                        tree_squares += 1
                    
            
                tr = row.find("#", tr+1)
            
            tl = row.find("#", tl+1, len(row)-2)
        




    print(tree_squares)

main()
