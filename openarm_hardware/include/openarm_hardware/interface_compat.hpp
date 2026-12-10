// Copyright 2025 Enactic, Inc.
//
// Licensed under the Apache License, Version 2.0 (the "License");
// you may not use this file except in compliance with the License.
// You may obtain a copy of the License at
//
//     http://www.apache.org/licenses/LICENSE-2.0
//
// Unless required by applicable law or agreed to in writing, software
// distributed under the License is distributed on an "AS IS" BASIS,
// WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
// See the License for the specific language governing permissions and
// limitations under the License.

#pragma once

#include "hardware_interface/handle.hpp"

#if defined(__has_include)
#if __has_include("hardware_interface/version.h")
#include "hardware_interface/version.h"
#endif
#endif

// ros2_control 6.14 (ROS 2 Lyrical) replaced pointer-backed interfaces with
// value-holding handles: a hardware component can no longer export an
// interface that points at its own array. The base class now creates the
// handles from the URDF and keeps them in joint_states_ / joint_commands_;
// the component copies values in and out of them every cycle.
//
// OPENARM_HW_VALUE_HANDLES selects that API (1) or the pointer API used by
// older distros such as Jazzy (0), so the same source builds on both.
#ifdef HARDWARE_INTERFACE_VERSION_GTE
#if HARDWARE_INTERFACE_VERSION_GTE(6, 14, 0)
#define OPENARM_HW_VALUE_HANDLES 1
#endif
#endif

#ifndef OPENARM_HW_VALUE_HANDLES
#define OPENARM_HW_VALUE_HANDLES 0
#endif
