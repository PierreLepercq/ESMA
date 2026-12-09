from maya import cmds

def create_dna_group(width: float = 20, height: float = 1) -> str:
    
    w = width
    h = height
    
    cube1: str = cmds.polyCube(name='Cube_1')
    cube2: str = cmds.polyCube(name='Cube_2')
        
    cmds.setAttr(cube1[0] + '.translateX', w/2)
    cmds.setAttr(cube2[0] + '.translateX', -(w/2))
    
    cube_mid = cmds.polyCube(name='Middle_Branch')
    cmds.scale(w, h/2, h/2, cube_mid[0])
    
    dna_group: str = cmds.group(cube1[0], cube2[0], cube_mid[0], name = 'Grp_DNA')
    
    return dna_group

def create_dna_finished(dna_group, num: int=30, space: float=1, rot: float = 10) -> None:

    num = num
    space = space
    rot = rot
    dna = dna_group
    for n in range(num):
        copy = cmds.duplicate(dna)[0]
        cmds.move(0, n+space, 0, copy)
        cmds.rotate(0, rot*n+rot, copy)

    return None
def create_dna(width: float = 20, 
               height: float = 1,
               num: int=30, 
               space: float=1, 
               rot: float = 10):
    
    dna = create_dna_group(width, height)
    create_dna_finished(dna, num, space, rot)

if __name__ == "__main__":

    create_dna()

