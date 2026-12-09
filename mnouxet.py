from maya import cmds

nbr_branches = 10
cube_scale = 0.5
segment_scale = 0.1
dna_width = 2
dna_grp = "dna_grp"

if cmds.objExists(dna_grp):
    cmds.delete(dna_grp)

    for i in range(nbr_branches):
        dna_group_name = dna_grp + str(i)
    print(dna_group_name)
    '''
  
    dna_group = cmds.group(empty=True, name=dna_grp)

    mycube = cmds.polyCube(name="dna_left")
    cmds.parent (mycube, dna_grp)
    cmds.scale(cube_scale, cube_scale, cube_scale, mycube)
    cmds.move(dna_width, 0, 0, mycube) 

    dna_group = cmds.group(empty=True, name=dna_grp)

    mycube = cmds.polyCube(name="dna_right")
    cmds.parent (mycube, dna_grp)
    cmds.scale(cube_scale, cube_scale, cube_scale, mycube)
    cmds.move(-dna_width, 0, 0, mycube)


    mycube = cmds.polyCube(name="dna_middle")
    cmds.parent (mycube, dna_grp)
    cmds.scale(dna_width*2, segment_scale, segment_scale, mycube)
    '''
    ssh - keygen - t rsa
