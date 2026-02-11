#
# Copyright (c) FIRST and other WPILib contributors.
# Open Source Software; you can modify and/or share it under the terms of
# the WPILib BSD license file in the root directory of this project.
#

import commands2
import rev
import wpilib

from constants import FuelConstants


class CANFuelSubsystem(commands2.Subsystem):
    def __init__(self) -> None:
        super().__init__()

        # create motors for each of the motors on the launcher mechanism
        self.intakeLauncherRoller = rev.SparkMax(
            FuelConstants.INTAKE_LAUNCHER_MOTOR_ID,
            rev.SparkLowLevel.MotorType.kBrushed,
        )
        self.feederRoller = rev.SparkMax(
            FuelConstants.FEEDER_MOTOR_ID, rev.SparkLowLevel.MotorType.kBrushed
        )

        # put default values for various fuel operations onto the dashboard
        # all methods in this subsystem pull their values from the dashboard to allow
        # you to tune the values easily, and then replace the values in constants.py
        # with your new values.
        wpilib.SmartDashboard.putNumber(
            "Intaking feeder roller value", FuelConstants.INTAKING_FEEDER_VOLTAGE
        )
        wpilib.SmartDashboard.putNumber(
            "Intaking intake roller value", FuelConstants.INTAKING_INTAKE_VOLTAGE
        )
        wpilib.SmartDashboard.putNumber(
            "Launching feeder roller value", FuelConstants.LAUNCHING_FEEDER_VOLTAGE
        )
        wpilib.SmartDashboard.putNumber(
            "Launching launcher roller value", FuelConstants.LAUNCHING_LAUNCHER_VOLTAGE
        )
        wpilib.SmartDashboard.putNumber(
            "Spin-up feeder roller value", FuelConstants.SPIN_UP_FEEDER_VOLTAGE
        )

        # create the configuration for the feeder roller, set a current limit and
        # apply the config to the controller
        feederConfig = rev.SparkMaxConfig()
        feederConfig.smartCurrentLimit(FuelConstants.FEEDER_MOTOR_CURRENT_LIMIT)
        self.feederRoller.configure(
            feederConfig,
            rev.ResetMode.kResetSafeParameters,
            rev.PersistMode.kPersistParameters,
        )

        # create the configuration for the launcher roller, set a current limit,
        # set the motor to inverted so that positive values are used for both
        # intaking and launching, and apply the config to the controller
        launcherConfig = rev.SparkMaxConfig()
        launcherConfig.inverted(True)
        launcherConfig.smartCurrentLimit(FuelConstants.LAUNCHER_MOTOR_CURRENT_LIMIT)
        self.intakeLauncherRoller.configure(
            launcherConfig,
            rev.ResetMode.kResetSafeParameters,
            rev.PersistMode.kPersistParameters,
        )

    # A method to set the rollers to values for intaking
    def intake(self) -> None:
        self.feederRoller.setVoltage(
            wpilib.SmartDashboard.getNumber(
                "Intaking feeder roller value", FuelConstants.INTAKING_FEEDER_VOLTAGE
            )
        )
        self.intakeLauncherRoller.setVoltage(
            wpilib.SmartDashboard.getNumber(
                "Intaking intake roller value", FuelConstants.INTAKING_INTAKE_VOLTAGE
            )
        )

    # A method to set the rollers to values for ejecting fuel out the intake. Uses
    # the same values as intaking, but in the opposite direction.
    def eject(self) -> None:
        self.feederRoller.setVoltage(
            -1
            * wpilib.SmartDashboard.getNumber(
                "Intaking feeder roller value", FuelConstants.INTAKING_FEEDER_VOLTAGE
            )
        )
        self.intakeLauncherRoller.setVoltage(
            -1
            * wpilib.SmartDashboard.getNumber(
                "Intaking intake roller value", FuelConstants.INTAKING_INTAKE_VOLTAGE
            )
        )

    # A method to set the rollers to values for launching.
    def launch(self) -> None:
        self.feederRoller.setVoltage(
            wpilib.SmartDashboard.getNumber(
                "Launching feeder roller value", FuelConstants.LAUNCHING_FEEDER_VOLTAGE
            )
        )
        self.intakeLauncherRoller.setVoltage(
            wpilib.SmartDashboard.getNumber(
                "Launching launcher roller value",
                FuelConstants.LAUNCHING_LAUNCHER_VOLTAGE,
            )
        )

    # A method to stop the rollers
    def stop(self) -> None:
        self.feederRoller.set(0)
        self.intakeLauncherRoller.set(0)

    # A method to spin up the launcher roller while spinning the feeder roller to
    # push Fuel away from the launcher
    def spinUp(self) -> None:
        self.feederRoller.setVoltage(
            wpilib.SmartDashboard.getNumber(
                "Spin-up feeder roller value", FuelConstants.SPIN_UP_FEEDER_VOLTAGE
            )
        )
        self.intakeLauncherRoller.setVoltage(
            wpilib.SmartDashboard.getNumber(
                "Launching launcher roller value",
                FuelConstants.LAUNCHING_LAUNCHER_VOLTAGE,
            )
        )

    # A command factory to turn the spinUp method into a command that requires this
    # subsystem
    def spinUpCommand(self) -> commands2.Command:
        return self.run(self.spinUp)

    # A command factory to turn the launch method into a command that requires this
    # subsystem
    def launchCommand(self) -> commands2.Command:
        return self.run(self.launch)
