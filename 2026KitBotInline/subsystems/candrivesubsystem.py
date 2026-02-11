#
# Copyright (c) FIRST and other WPILib contributors.
# Open Source Software; you can modify and/or share it under the terms of
# the WPILib BSD license file in the root directory of this project.
#

import typing

import commands2
import rev
from wpilib.drive import DifferentialDrive

from constants import DriveConstants


class CANDriveSubsystem(commands2.Subsystem): #command call methods on this to drive motors
    def __init__(self) -> None:
        super().__init__()

        # create motors for drive
        self.leftLeader = rev.SparkMax(
            DriveConstants.LEFT_LEADER_ID, rev.SparkLowLevel.MotorType.kBrushed
        )
        self.leftFollower = rev.SparkMax(
            DriveConstants.LEFT_FOLLOWER_ID, rev.SparkLowLevel.MotorType.kBrushed
        )
        self.rightLeader = rev.SparkMax(
            DriveConstants.RIGHT_LEADER_ID, rev.SparkLowLevel.MotorType.kBrushed
        )
        self.rightFollower = rev.SparkMax(
            DriveConstants.RIGHT_FOLLOWER_ID, rev.SparkLowLevel.MotorType.kBrushed
        )

        # Set can timeout. Because this project only sets parameters once on
        # construction, the timeout can be long without blocking robot operation.
        self.leftLeader.setCANTimeout(250)
        self.rightLeader.setCANTimeout(250)
        self.leftFollower.setCANTimeout(250)
        self.rightFollower.setCANTimeout(250)

        # Create the configuration to apply to motors. Voltage compensation helps
        # the robot perform more similarly on different battery voltages.
        config = rev.SparkMaxConfig()
        config.voltageCompensation(12)
        config.smartCurrentLimit(DriveConstants.DRIVE_MOTOR_CURRENT_LIMIT)

        # Set configuration to follow each leader and then apply it to corresponding
        # follower.
        config.follow(self.leftLeader)
        self.leftFollower.configure(
            config,
            rev.ResetMode.kResetSafeParameters,
            rev.PersistMode.kPersistParameters,
        )
        config.follow(self.rightLeader)
        self.rightFollower.configure(
            config,
            rev.ResetMode.kResetSafeParameters,
            rev.PersistMode.kPersistParameters,
        )

        # Remove following, then apply config to right leader
        config.disableFollowerMode()
        self.rightLeader.configure(
            config,
            rev.ResetMode.kResetSafeParameters,
            rev.PersistMode.kPersistParameters,
        )
        # Set config to inverted and then apply to left leader. Set Left side
        # inverted so that positive values drive both sides forward
        config.inverted(True)
        self.leftLeader.configure(
            config,
            rev.ResetMode.kResetSafeParameters,
            rev.PersistMode.kPersistParameters,
        )

        # set up differential drive class
        self.drive = DifferentialDrive(self.leftLeader, self.rightLeader)

    # Command factory to create command to drive the robot with joystick inputs.
    def driveArcade(
        self, xSpeed: typing.Callable[[], float], zRotation: typing.Callable[[], float]
    ) -> commands2.Command:
        return self.run(lambda: self.drive.arcadeDrive(xSpeed(), zRotation()))

# Note: Some code calls driveArcade with floats; some uses callables.
# Keep interfaces consistent (either add an overload-style helper or rename methods).
