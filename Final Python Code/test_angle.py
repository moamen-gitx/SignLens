#test_angle.py (throwaway test, not part of the final project)
import cam_vision as cam_vis

print(round(cam_vis.compute_angle((1, 0, 0), (0, 0, 0), (0, 1, 0)), 1)) #expected 90.0
print(round(cam_vis.compute_angle((1, 0, 0), (0, 0, 0), (-1, 0, 0)), 1)) #expected 180.0
print(round(cam_vis.compute_angle((1, 0, 0), (0, 0, 0), (1, 1, 0)), 1)) #expected 45.0
print(round(cam_vis.compute_angle((1, 0, 0), (0, 0, 0), (0, 0, 0)), 1)) #expected 180.0 (two points are the same)
print(round(cam_vis.compute_distance((0, 0, 0), (1, 2, 2)), 1)) #expected 3.0