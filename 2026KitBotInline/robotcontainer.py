#
# Copyright (c) FIRST and other WPILib contributors.
# Open Source Software; you can modify and/or share it under the terms of
# the WPILib BSD license file in the root directory of this project.
#

import wpilib
import commands2
import commands2.button

from commands.autos import Autos
from constants import FuelConstants, OperatorConstants
from subsystems.candrivesubsystem import CANDriveSubsystem
from subsystems.canfuelsubsystem import CANFuelSubsystem


class RobotContainer:
    def __init__(self) -> None:
        # The robot's subsystems
        self.driveSubsystem = CANDriveSubsystem()
        self.ballSubsystem = CANFuelSubsystem()

        # The driver's controller
        self.driverController = commands2.button.CommandXboxController(
            OperatorConstants.DRIVER_CONTROLLER_PORT
        )

        # The operator's controller
        self.operatorController = commands2.button.CommandXboxController(
            OperatorConstants.OPERATOR_CONTROLLER_PORT
        )

        # The autonomous chooser
        self.autoChooser = wpilib.SendableChooser()

        self.configureBindings()

        # Set the options to show up in the Dashboard for selecting auto modes.
        self.autoChooser.setDefaultOption(
            "Autonomous", Autos.exampleAuto(self.driveSubsystem, self.ballSubsystem)
        )
        wpilib.SmartDashboard.putData("Autonomous", self.autoChooser)

    def configureBindings(self) -> None:
        # While the left bumper on operator controller is held, intake Fuel
        self.operatorController.leftBumper().whileTrue(
            self.ballSubsystem.runEnd(
                self.ballSubsystem.intake, self.ballSubsystem.stop
            )
        )
        # While the right bumper on the operator controller is held, spin up for 1
        # second, then launch fuel. When the button is released, stop.
        self.operatorController.rightBumper().whileTrue(
            self.ballSubsystem.spinUpCommand()
            .withTimeout(FuelConstants.SPIN_UP_SECONDS)
            .andThen(self.ballSubsystem.launchCommand())
            .finallyDo(lambda _: self.ballSubsystem.stop())
        )
        # While the A button is held on the operator controller, eject fuel back out
        # the intake
        self.operatorController.a().whileTrue(
            self.ballSubsystem.runEnd(self.ballSubsystem.eject, self.ballSubsystem.stop)
        )

        # Set the default command for the drive subsystem to the command provided by
        # factory with the values provided by the joystick axes on the driver
        # controller. The Y axis of the controller is inverted so that pushing the
        # stick away from you (a negative value) drives the robot forwards (a positive
        # value). The X-axis is also inverted so a positive value (stick to the right)
        # results in clockwise rotation (front of the robot turning right). Both axes
        # are also scaled down so the rotation is more easily controllable.
        self.driveSubsystem.setDefaultCommand(
            self.driveSubsystem.driveArcade(
                lambda: -self.driverController.getLeftY()
                * OperatorConstants.DRIVE_SCALING,
                lambda: -self.driverController.getRightX()
                * OperatorConstants.ROTATION_SCALING,
            )
        )

    def getAutonomousCommand(self) -> commands2.Command:
        return self.autoChooser.getSelected()
