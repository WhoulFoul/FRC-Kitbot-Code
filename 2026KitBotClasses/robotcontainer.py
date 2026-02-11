#
# Copyright (c) FIRST and other WPILib contributors.
# Open Source Software; you can modify and/or share it under the terms of
# the WPILib BSD license file in the root directory of this project.
#

#For robotics team: this is the most important file and essentially creates subsystems like drive, intake shooter, and more. 
#It also creates controllers like driver, defines button bindings, sets default commands and sets autonomous chooser (what makes the robot go into auto).

import wpilib
import commands2 #command scheduler
import commands2.button #controller button system
import commands2.cmd

from constants import OperatorConstants
from commands.drive import Drive
from commands.eject import Eject
from commands.exampleauto import ExampleAuto
from commands.intake import Intake
from commands.launchsequence import LaunchSequence
from subsystems.candrivesubsystem import CANDriveSubsystem
from subsystems.canfuelsubsystem import CANFuelSubsystem


class RobotContainer:
    def __init__(self) -> None: #what runs when the robot boots
        # The robot's subsystems
        self.driveSubsystem = CANDriveSubsystem() #control drivetrain motors
        self.fuelSubsystem = CANFuelSubsystem() #controls fuel mechanism (intake/shooter/feeder stuff)

        # The driver's controller
        self.driverController = commands2.button.CommandXboxController( #this controller drives the robot
            OperatorConstants.DRIVER_CONTROLLER_PORT
        )

        # The operator's controller
        self.operatorController = commands2.button.CommandXboxController( #this controller runs mechanisms
            OperatorConstants.OPERATOR_CONTROLLER_PORT
        )

        # The autonomous chooser
        self.autoChooser = wpilib.SendableChooser() #makes a dropdown on the driver station dashboard to select which auto runs 

        self.configureBindings()

        # Set the options to show up in the Dashboard for selecting auto modes.
        self.autoChooser.setDefaultOption(
            "Autonomous", ExampleAuto(self.driveSubsystem, self.fuelSubsystem)
        )
        wpilib.SmartDashboard.putData("Autonomous", self.autoChooser) #default autonomous routine should be set.

    def configureBindings(self) -> None:
        # While the left bumper on operator controller is held, intake Fuel by running the Intake command
        self.operatorController.leftBumper().whileTrue(Intake(self.fuelSubsystem))
        # While the right bumper on the operator controller is held, spin up for 1
        # second, then launch fuel. When the button is released, stop.
        self.operatorController.rightBumper().whileTrue(
            LaunchSequence(self.fuelSubsystem)
        )
        # While the A button is held on the operator controller, eject fuel back out
        # the intake
        self.operatorController.a().whileTrue(Eject(self.fuelSubsystem))

        # Set the default command for the drive subsystem to the command provided by
        # factory with the values provided by the joystick axes on the driver
        # controller.
        self.driveSubsystem.setDefaultCommand( #runs when nothing else is using the driveSubsystem. Continuously reads joystick axes and drives the robot.
            Drive(self.driveSubsystem, self.driverController)
        )

        self.fuelSubsystem.run(lambda: self.fuelSubsystem.stop())

    def getAutonomousCommand(self) -> commands2.Command:
        return self.autoChooser.getSelected()
