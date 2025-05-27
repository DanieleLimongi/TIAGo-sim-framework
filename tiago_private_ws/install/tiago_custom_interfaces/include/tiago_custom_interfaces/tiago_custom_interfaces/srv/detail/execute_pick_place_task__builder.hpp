// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from tiago_custom_interfaces:srv/ExecutePickPlaceTask.idl
// generated code does not contain a copyright notice

#ifndef TIAGO_CUSTOM_INTERFACES__SRV__DETAIL__EXECUTE_PICK_PLACE_TASK__BUILDER_HPP_
#define TIAGO_CUSTOM_INTERFACES__SRV__DETAIL__EXECUTE_PICK_PLACE_TASK__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "tiago_custom_interfaces/srv/detail/execute_pick_place_task__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace tiago_custom_interfaces
{

namespace srv
{

namespace builder
{

class Init_ExecutePickPlaceTask_Request_place_pose
{
public:
  explicit Init_ExecutePickPlaceTask_Request_place_pose(::tiago_custom_interfaces::srv::ExecutePickPlaceTask_Request & msg)
  : msg_(msg)
  {}
  ::tiago_custom_interfaces::srv::ExecutePickPlaceTask_Request place_pose(::tiago_custom_interfaces::srv::ExecutePickPlaceTask_Request::_place_pose_type arg)
  {
    msg_.place_pose = std::move(arg);
    return std::move(msg_);
  }

private:
  ::tiago_custom_interfaces::srv::ExecutePickPlaceTask_Request msg_;
};

class Init_ExecutePickPlaceTask_Request_pick_pose
{
public:
  explicit Init_ExecutePickPlaceTask_Request_pick_pose(::tiago_custom_interfaces::srv::ExecutePickPlaceTask_Request & msg)
  : msg_(msg)
  {}
  Init_ExecutePickPlaceTask_Request_place_pose pick_pose(::tiago_custom_interfaces::srv::ExecutePickPlaceTask_Request::_pick_pose_type arg)
  {
    msg_.pick_pose = std::move(arg);
    return Init_ExecutePickPlaceTask_Request_place_pose(msg_);
  }

private:
  ::tiago_custom_interfaces::srv::ExecutePickPlaceTask_Request msg_;
};

class Init_ExecutePickPlaceTask_Request_object_name
{
public:
  Init_ExecutePickPlaceTask_Request_object_name()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ExecutePickPlaceTask_Request_pick_pose object_name(::tiago_custom_interfaces::srv::ExecutePickPlaceTask_Request::_object_name_type arg)
  {
    msg_.object_name = std::move(arg);
    return Init_ExecutePickPlaceTask_Request_pick_pose(msg_);
  }

private:
  ::tiago_custom_interfaces::srv::ExecutePickPlaceTask_Request msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::tiago_custom_interfaces::srv::ExecutePickPlaceTask_Request>()
{
  return tiago_custom_interfaces::srv::builder::Init_ExecutePickPlaceTask_Request_object_name();
}

}  // namespace tiago_custom_interfaces


namespace tiago_custom_interfaces
{

namespace srv
{

namespace builder
{

class Init_ExecutePickPlaceTask_Response_message
{
public:
  explicit Init_ExecutePickPlaceTask_Response_message(::tiago_custom_interfaces::srv::ExecutePickPlaceTask_Response & msg)
  : msg_(msg)
  {}
  ::tiago_custom_interfaces::srv::ExecutePickPlaceTask_Response message(::tiago_custom_interfaces::srv::ExecutePickPlaceTask_Response::_message_type arg)
  {
    msg_.message = std::move(arg);
    return std::move(msg_);
  }

private:
  ::tiago_custom_interfaces::srv::ExecutePickPlaceTask_Response msg_;
};

class Init_ExecutePickPlaceTask_Response_success
{
public:
  Init_ExecutePickPlaceTask_Response_success()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ExecutePickPlaceTask_Response_message success(::tiago_custom_interfaces::srv::ExecutePickPlaceTask_Response::_success_type arg)
  {
    msg_.success = std::move(arg);
    return Init_ExecutePickPlaceTask_Response_message(msg_);
  }

private:
  ::tiago_custom_interfaces::srv::ExecutePickPlaceTask_Response msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::tiago_custom_interfaces::srv::ExecutePickPlaceTask_Response>()
{
  return tiago_custom_interfaces::srv::builder::Init_ExecutePickPlaceTask_Response_success();
}

}  // namespace tiago_custom_interfaces

#endif  // TIAGO_CUSTOM_INTERFACES__SRV__DETAIL__EXECUTE_PICK_PLACE_TASK__BUILDER_HPP_
