from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .session import Base

class AppUser(Base):
    __tablename__ = 'app_users'
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(150), unique=True, index=True, nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    is_active = Column(Boolean(), default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    roles = relationship('UserRole', back_populates='user')

class Role(Base):
    __tablename__ = 'roles'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)
    description = Column(Text)

    permissions = relationship('RolePermission', back_populates='role')
    users = relationship('UserRole', back_populates='role')

class Permission(Base):
    __tablename__ = 'permissions'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(150), unique=True, nullable=False)
    description = Column(Text)

class RolePermission(Base):
    __tablename__ = 'role_permissions'
    id = Column(Integer, primary_key=True, index=True)
    role_id = Column(Integer, ForeignKey('roles.id'))
    permission_id = Column(Integer, ForeignKey('permissions.id'))

    role = relationship('Role', back_populates='permissions')
    permission = relationship('Permission')

class UserRole(Base):
    __tablename__ = 'user_roles'
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('app_users.id'))
    role_id = Column(Integer, ForeignKey('roles.id'))

    user = relationship('AppUser', back_populates='roles')
    role = relationship('Role', back_populates='users')

class Function(Base):
    __tablename__ = 'functions'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    description = Column(Text)

class Unit(Base):
    __tablename__ = 'units'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    description = Column(Text)

class Location(Base):
    __tablename__ = 'locations'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    address = Column(Text)

class EmailLog(Base):
    __tablename__ = 'email_logs'
    id = Column(Integer, primary_key=True, index=True)
    to_address = Column(String(255))
    subject = Column(String(255))
    body = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class LoginAttemptLog(Base):
    __tablename__ = 'login_attempt_logs'
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(150))
    successful = Column(Boolean(), default=False)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())

class PasswordHistory(Base):
    __tablename__ = 'password_histories'
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('app_users.id'))
    hashed_password = Column(String(255))
    changed_at = Column(DateTime(timezone=True), server_default=func.now())

class LoginToken(Base):
    __tablename__ = 'login_tokens'
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('app_users.id'))
    token = Column(String(500))
    expires_at = Column(DateTime(timezone=True))
