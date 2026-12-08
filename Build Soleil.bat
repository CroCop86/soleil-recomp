@echo off
title Soleil Recomp builder
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0tools\builder.ps1" %*
