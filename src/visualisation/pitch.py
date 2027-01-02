import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle

from calibration.homography import project_players


def draw_pitch(players):
    fig, ax = plt.subplots(figsize=(12, 8))

    outline = Rectangle(
        (0, 0), 105, 68,
        fill=False,
        edgecolor="green"
    )

    ax.plot([52.5, 52.5], [0, 68], color="green")

    circle = Circle((52.5, 34), 9.15, fill=False, edgecolor="green")
    ax.add_patch(circle)

    for i, (x, y) in enumerate(players):
        ax.scatter(x, y)
        ax.text(x + 0.5, y + 0.5, str(i + 1))

    ax.add_patch(outline)

    ax.set_xlim(-2, 107)
    ax.set_ylim(-2, 70)
    ax.set_aspect("equal")

    plt.show()

from calibration.homography import compute_homography, project_players

image_points = [
    (200, 100),
    (800, 100),
    (1000, 600),
    (50, 600)
]

pitch_points = [
    (0, 0),
    (105, 0),
    (105, 68),
    (0, 68)
]

H = compute_homography(image_points, pitch_points)

bboxes = [
    [180, 150, 220, 250],
    [480, 200, 520, 350],
    [780, 250, 820, 450]
]

players = project_players(bboxes, H)

draw_pitch(players)