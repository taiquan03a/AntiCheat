import { NextRequest, NextResponse } from 'next/server';
import { cookies } from 'next/headers';
import { prisma } from '../../../prisma/client';

export async function GET(request: NextRequest) {
  try {
    const cookieStore = await cookies();
    const userId = cookieStore.get('userId');

    if (!userId) {
      return NextResponse.json({
        success: false,
        message: 'Not authenticated'
      });
    }

    const user = await prisma.user.findUnique({
      where: { id: parseInt(userId.value) }
    });

    if (!user) {
      return NextResponse.json({
        success: false,
        message: 'User not found'
      });
    }

    return NextResponse.json({
      success: true,
      username: user.username,
      userId: user.id
    });

  } catch (error) {
    console.error('Error checking auth:', error);
    return NextResponse.json({
      success: false,
      message: 'Internal server error'
    }, { status: 500 });
  }
}
