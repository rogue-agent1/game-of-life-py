class Life:
    PATTERNS={"glider":[(0,1),(1,2),(2,0),(2,1),(2,2)],"blinker":[(1,0),(1,1),(1,2)],"block":[(0,0),(0,1),(1,0),(1,1)],"beacon":[(0,0),(0,1),(1,0),(2,3),(3,2),(3,3)],"toad":[(1,1),(1,2),(1,3),(2,0),(2,1),(2,2)]}
    def __init__(s,w=20,h=20): s.w,s.h=w,h;s.cells=set()
    def add_pattern(s,name,x=0,y=0):
        for dy,dx in s.PATTERNS.get(name,[]): s.cells.add((x+dx,y+dy))
    def step(s):
        neighbors={}
        for x,y in s.cells:
            for dx in(-1,0,1):
                for dy in(-1,0,1):
                    if dx or dy: neighbors[(x+dx,y+dy)]=neighbors.get((x+dx,y+dy),0)+1
        new=set()
        for pos,cnt in neighbors.items():
            if cnt==3 or(cnt==2 and pos in s.cells): new.add(pos)
        s.cells=new
    def display(s):
        for y in range(s.h):
            print("".join("#" if(x,y) in s.cells else "." for x in range(s.w)))
    def population(s): return len(s.cells)
def demo():
    life=Life(15,10);life.add_pattern("glider",1,1);life.add_pattern("blinker",10,5)
    print("Gen 0:");life.display()
    for i in range(1,4): life.step()
    print(f"Gen 3 (pop={life.population()}):");life.display()
if __name__=="__main__": demo()
