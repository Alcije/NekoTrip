class MovementController:
    def small_happy_move(self):
        # Later: move ears, tail, head or tiny legs with servos.
        return "wiggle"

    def shoulder_mode(self, name, face):
        return f"{name} relaxes on your shoulder, holds position gently and watches quietly {face}"

    def walk_like_cat(self):
        # Placeholder for a real gait controller.
        steps = ["front left", "back right", "front right", "back left"]
        return " -> ".join(steps)

    def stop(self):
        return "motors stopped"
