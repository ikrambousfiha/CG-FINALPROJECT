import igl
import numpy as np
import open3d as o3d

V, F = igl.read_triangle_mesh("hand.obj")
V = V.astype(np.float64)
F = F.astype(np.int32)
print("Vertices:", V.shape)
print("Faces:", F.shape)

# Create mesh
mesh = o3d.geometry.TriangleMesh()
mesh.vertices = o3d.utility.Vector3dVector(V)
mesh.triangles = o3d.utility.Vector3iVector(F)
mesh.compute_vertex_normals()

# ARAP deformation setup
b = np.array([200, 450, 700, 900], dtype=np.int32)
bc = V[b].copy()
bc[1] += [0, 0.3, 0]
bc[2] += [0, 0.4, 0]
bc[3] += [0, 0.25, 0]

# ARAP deformation using libigl Python bindings
arap_data = igl.ARAPData()
arap_data.energy = igl.ARAP_ENERGY_TYPE_SPOKES_AND_RIMS
igl.arap_precomputation(V, F, 3, b, arap_data)

# Solve ARAP with constraints
V_arap = np.copy(V)  # Start with original vertices
igl.arap_solve(bc, arap_data, V_arap)

# Update mesh with ARAP result and visualize
mesh.vertices = o3d.utility.Vector3dVector(V_arap)
mesh.compute_vertex_normals()

o3d.visualization.draw_geometries([mesh])