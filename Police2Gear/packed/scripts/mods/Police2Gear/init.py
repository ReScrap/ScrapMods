import Scrap
import SAct
import SVec
import sys

FusionCam = None
logger = None

try:
    logger = __import__("Logger").Logger("Police")
except Exception:
    pass


def log(msg):
    if logger is not None:
        logger.info(msg)
    else:
        Scrap.Print("[STRNG][Police] " + str(msg) + "\n")


def Init():
    import Init
    global FusionTime

    SAct.SetCls("ActionPress", "Mod_police2gear.GetGear")

    if Init.Outdoor:
        return

    SAct.CreateAction("ActionFusion")
    SAct.SetAct("AnmFilePath", "Models/Chars/Police/Anm/Police_Fusion.M3D")
    SAct.SetAct("isLoop", 0)
    SAct.SetAct("PriorityLevel", 200)

    SAct.SetAct("AddEventAtTime", 0)
    SAct.SetAct("EventName", "ActionFusionInit")
    SAct.SetAct("EventFunc", "!FXPoliceGearConversion")
    SAct.SetAct("EventDiscardable", 0)

    FusionTime = SAct.GetAct("AnmTotalTime")
    SAct.SetAct("AddEventAtTime", FusionTime)
    SAct.SetAct("EventName", "ActionFusionInit")
    SAct.SetAct("EventFunc", "Mod_police2gear.ChangeToGear")
    SAct.SetAct("EventDiscardable", 0)


def GetGear(EntityName):
    import Init
    me = Scrap.GetEntity(EntityName)
    if Init.Outdoor or not me or me.UsrControl != 0 or me.Action == "ActionFusion":
        return

    me.Action = "ActionFusion"
    if me.Action == "ActionFusion":
        try:
            StartGearCamera(me)
        except Exception:
            StopGearCamera()
            log("Skipping Gear camera: " + str(sys.exc_info()[1]))


def StartGearCamera(me):
    global FusionCam
    cam = Scrap.GetEntity(Scrap.GetCam(0))
    if not cam or not cam.IsType("FCam") or cam.FreeCam or cam.Target != me.Name:
        return

    # Measure the Gear camera relative to the floor without spawning another character.
    model = Scrap.CreateEntity("PoliceGearCamera", 0, 0, 0, "Obj")
    if not model:
        return
    try:
        model.SetModel("Models/Chars/Gear/Gear.M3D")
        x, y, z = model.CamTgt
        height = model.NodePos_DC_Root[1] - model.NodePos_DC_Floor[1]
    finally:
        model.Del()

    target = x, y+height-me.FloorDist, z
    FusionCam = me.Name, cam.Name, me.CamTgt, cam.AddTurn, cam.CamDist, cam.CamAng, cam.Fov, target
    MoveGearCamera(Scrap.GetTime())


def MoveGearCamera(start=None):
    if not FusionCam:
        return

    name, camera, offset, turn, dist, angle, fov, target = FusionCam
    me = Scrap.GetEntity(name)
    cam = Scrap.GetEntity(camera)
    if not me or me.Life <= 0 or me.UsrControl != 0 or (start is not None and me.Action != "ActionFusion"):
        StopGearCamera()
        return
    if not cam or Scrap.GetCam(0) != camera or cam.Target != name or cam.FreeCam:
        StopGearCamera()
        return

    now = Scrap.GetTime()
    t = 1.0
    if start is not None:
        t = min(1.0, max(0.0, (now-start)/FusionTime))
    s = t*t*(3.0-2.0*t)

    # Gear.Init sets CamDist, CamAng and FOV to 400, -5 and 100.
    me.CamTgt = SVec.Add(offset, SVec.Prod(SVec.Sub(target, offset), s))
    cam.AddTurn = turn + 360.0*s
    cam.CamDist = dist + (400.0-dist)*s
    cam.CamAng = angle + (-5.0-angle)*s
    cam.Fov = fov + (100.0-fov)*s

    if start is not None:
        Scrap.AddScheduledFunc(now+0.001, MoveGearCamera, (start,), "PoliceGearCamera")


def StopGearCamera():
    global FusionCam
    if not FusionCam:
        return

    name, camera, offset, turn, dist, angle, fov, target = FusionCam
    FusionCam = None
    me = Scrap.GetEntity(name)
    cam = Scrap.GetEntity(camera)
    if me and me.ActCtrl == "Police":
        me.CamTgt = offset
    if cam:
        cam.AddTurn = turn
        if cam.Target == name:
            cam.CamDist = dist
            cam.CamAng = angle
            cam.Fov = fov


def ChangeToGear(EntityName, EventName, Time):
    # Let the animation callback return before removing its owner.
    log("Fusion ended: " + EntityName)
    Scrap.AddScheduledFunc(Scrap.GetTime()+0.01, EquipGear, (EntityName,))
    if FusionCam:
        Scrap.DeleteScheduledFuncs("PoliceGearCamera")
        MoveGearCamera()


def EquipGear(EntityName):
    try:
        CreateGear(EntityName)
    finally:
        StopGearCamera()


def CreateGear(EntityName):
    import Chars
    me = Scrap.UsrEntity(0)
    if not me or me.Name != EntityName or me.ActCtrl != "Police" or me.Life <= 0:
        return

    if EntityName == "PlayerZ":
        PlName = "Player0"
    else:
        PlName = "PlayerZ"

    if Scrap.GetEntity(PlName):
        log("Already in use: " + PlName)
        return

    log("Loading Gear")
    Chars.LoadRes("Gear")
    if not SAct.GetClass("Gear"):
        log("Gear class unavailable")
        return

    # The conversion effect still uses nodes from the Police model.
    log("Creating Gear: " + PlName)
    me.UsrControl = -1
    gear = Chars.CreateMainChar(PlName, "Gear", me.Pos, me.Ang)
    if not gear:
        me.UsrControl = 0
        log("Could not create Gear")
        return

    gear.Life = me.Life
    gear.Energy = me.Energy
    gear.ViewAng = me.ViewAng

    me.Active = 0
    me.ActCtrl = ""
    me.Del()
    Chars.DiscardRes("Police")

    Chars.SetOnFloor(gear)
    gear.ForceAction = "PostFusion"
    Scrap.SetSaveVar("Char", "Gear")
    log("Gear ready: " + gear.Name)
