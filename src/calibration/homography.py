import numpy as np


# SUMMARY: get the middle of a detection box
def get_ground_point(bbox):
    return (bbox[0] + bbox[2]) / 2, bbox[3]

bbox = [240, 130, 285, 230]
print(get_ground_point(bbox))


# SUMMARY: builds part of the equation to solve for homography matrix from a point.
# needs another function to concatenate results into the final matrix to be used.
def build_rows(x, y, X, Y):
    return [
        [x, y, 1, 0, 0, 0, -X*x, -X*y],
        [0, 0, 0, x, y, 1, -Y*x, -Y*y]
    ]


# SUMMARY: builds the A matrix in Ah = b function that concatenates the rows to build 8x8 matrix to solve for homography matrix.
def build_matrix(image_points, pitch_points):
    A = []
    for img_point, pitch_point in zip(image_points, pitch_points):
        A.extend(build_rows(img_point[0], img_point[1], pitch_point[0], pitch_point[1]))

    return np.array(A)

# SUMMARY: builds the b component to solve for Ah = b
def build_vector(pitch_points):
    b = []
    for pitch_point in pitch_points:
        b.extend(pitch_point)

    return np.array(b)

# SUMMARY: Computes homography matrix
def compute_homography(image_points, pitch_points):
    A = build_matrix(image_points, pitch_points)
    b = build_vector(pitch_points)

    h = np.linalg.solve(A, b)  # Solve Ah = b
    h = np.append(h, 1)        # Set h33 = 1
    h = h.reshape(3, 3)        # Convert to homography matrix

    return h

# SUMMARY: screen to world point map
def transform_point(point, H):
    point = np.append(point, 1)
    world_vec = H @ point
    return world_vec[0]/world_vec[2], world_vec[1]/world_vec[2]


# SUMMARY: error validator
def validate_homography(image_points, pitch_points, H):
    if len(image_points) != len(pitch_points) or len(pitch_points) == 0:
        raise ValueError("Point lists must have equal, nonzero lengths")

    Cumu_error = 0
    for img_pt, pitch_pt in zip(image_points, pitch_points):
        predicted = transform_point(img_pt, H)
        real = pitch_pt
        Cumu_error += np.linalg.norm(np.array(predicted) - np.array(real))

    return Cumu_error/len(pitch_points)


# SUMMARY: transforms a list of bounded boxes to real world positions
def project_players(bboxes, H):
    worldPos = []
    for bbox in bboxes:
        screenPos = get_ground_point(bbox)
        worldPos.append(transform_point(screenPos, H))

    return worldPos