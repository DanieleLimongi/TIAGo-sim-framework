// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from tiago_custom_interfaces:srv/MoveTo.idl
// generated code does not contain a copyright notice

#ifndef TIAGO_CUSTOM_INTERFACES__SRV__DETAIL__MOVE_TO__BUILDER_HPP_
#define TIAGO_CUSTOM_INTERFACES__SRV__DETAIL__MOVE_TO__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "tiago_custom_interfaces/srv/detail/move_to__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace tiago_custom_interfaces
{

namespace srv
{

namespace builder
{

class Init_MoveTo_Request_goal
{
public:
  explicit Init_MoveTo_Request_goal(::tiago_custom_interfaces::srv::MoveTo_Request & msg)
  : msg_(msg)
  {}
  ::tiago_custom_interfaces::srv::MoveTo_Request goal(::tiago_custom_interfaces::srv::MoveTo_Request::_goal_type arg)
  {
    msg_.goal = std::move(arg);
    return std::move(msg_);
  }

private:
  ::tiago_custom_interfaces::srv::MoveTo_Request msg_;
};

class Init_MoveTo_Request_q_start
{
public:
  Init_MoveTo_Request_q_start()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_MoveTo_Request_goal q_start(::tiago_custom_interfaces::srv::MoveTo_Request::_q_start_type arg)
  {
    msg_.q_start = std::move(arg);
    return Init_MoveTo_Request_goal(msg_);
  }

private:
  ::tiago_custom_interfaces::srv::MoveTo_Request msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::tiago_custom_interfaces::srv::MoveTo_Request>()
{
  return tiago_custom_interfaces::srv::builder::Init_MoveTo_Request_q_start();
}

}  // namespace tiago_custom_interfaces


namespace tiago_custom_interfaces
{

namespace srv
{

namespace builder
{

class Init_MoveTo_Response_success
{
public:
  Init_MoveTo_Response_success()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  ::tiago_custom_interfaces::srv::MoveTo_Response success(::tiago_custom_interfaces::srv::MoveTo_Response::_success_type arg)
  {
    msg_.success = std::move(arg);
    return std::move(msg_);
  }

private:
  ::tiago_custom_interfaces::srv::MoveTo_Response msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::tiago_custom_interfaces::srv::MoveTo_Response>()
{
  return tiago_custom_interfaces::srv::builder::Init_MoveTo_Response_success();
}

}  // namespace tiago_custom_interfaces

#endif  // TIAGO_CUSTOM_INTERFACES__SRV__DETAIL__MOVE_TO__BUILDER_HPP_
