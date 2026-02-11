#
# Copyright (c) FIRST and other WPILib contributors.
# Open Source Software; you can modify and/or share it under the terms of
# the WPILib BSD license file in the root directory of this project.
#

import commands2.cmd

from subsystems.candrivesubsystem import CANDriveSubsystem
from subsystems.canfuelsubsystem import CANFuelSubsystem


class Autos:
    def __init__(self) -> None:
        raise Exception("This is a utility class!")

    @staticmethod
    def exampleAuto(driveSubsystem: CANDriveSubsystem, ballSubsystem: CANFuelSubsystem):
        return commands2.cmd.sequence(
            # Drive backwards for .25 seconds. The driveArcade command factory
            # creates a command which does not end which allows us to control
            # the timing using the withTimeout decorator
            driveSubsystem.driveArcade(lambda: 0.5, lambda: 0).withTimeout(0.25),
            # Stop driving. This line uses the regular driveArcade command factory so it
            # ends immediately after commanding the motors to stop
            driveSubsystem.driveArcade(lambda: 0, lambda: 0),
            # Spin up the launcher for 1 second and then launch balls for 9 seconds, for a
            # total of 10 seconds
            ballSubsystem.spinUpCommand().withTimeout(1),
            ballSubsystem.launchCommand().withTimeout(9),
            # Stop running the launcher
            ballSubsystem.runOnce(ballSubsystem.stop),
        )
