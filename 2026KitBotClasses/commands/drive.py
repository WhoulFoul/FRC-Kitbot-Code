#
# Copyright (c) FIRST and other WPILib contributors.
# Open Source Software; you can modify and/or share it under the terms of
# the WPILib BSD license file in the root directory of this project.
#

import commands2

from constants import OperatorConstants
from subsystems.candrivesubsystem import CANDriveSubsystem


class Drive(commands2.Command): #this command reads joystick input and drives the robot. default command for drive subsystem
    def __init__(self, driveSubsystem: CANDriveSubsystem, driverController) -> None:
        super().__init__()
        self.driveSubsystem = driveSubsystem
        self.controller = driverController
        self.addRequirements(self.driveSubsystem) #ensures no other command can control the driveSubsystem

    def execute(self) -> None:#runs every 20ms and reads joystick movement.
        self.driveSubsystem.driveArcade(
            -self.controller.getLeftY() * OperatorConstants.DRIVE_SCALING,
            -self.controller.getRightX() * OperatorConstants.ROTATION_SCALING,
        )

    def end(self, interrupted: bool) -> None: #runs when command is interrupted, robot disabled, or another command controls drive Subsystem.
        self.driveSubsystem.driveArcade(0, 0) #stops the motors for safety

    def isFinished(self) -> bool: #makes sure the command never ends on its own and only stops if interrupted
        return False
